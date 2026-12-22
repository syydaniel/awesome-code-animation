#!/usr/bin/env python3
"""在 GitHub 上搜还没收录的候选项目，整理成一个 Issue（每周更新同一个 Issue）。

只负责「找」，不会自动收录：画面是不是代码渲染、有没有调用生成模型或 Blender，
需要人看过 README 再决定。看过不收的项目请写进 data/excluded.json，以后就不会再出现。

用法：
    python scripts/discover.py            # 输出候选列表（Markdown）
    python scripts/discover.py --issue    # 创建或更新候选 Issue（需要 GITHUB_TOKEN 和 GITHUB_REPOSITORY）
"""
import datetime
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rules import ACTIVE_DAYS, AGENT_MIN_STARS_ACTIVE, MAIN_MIN_STARS_ACTIVE, NICHE_MIN_STARS_ACTIVE  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
REPO = os.environ.get("GITHUB_REPOSITORY", "syydaniel/awesome-code-animation")
ISSUE_TITLE = "每周候选项目"
MAX_ROWS = 60       # 表里最多列多少个，一次看得完
PER_STYLE = 5       # 每种画风最多占几行，免得一两种把表占满

# (搜索条件, 推荐画风, 门槛)。main 主流画风；niche 小众画风；agent 让 Claude / Opus 等写代码出片的项目（照样按画风归类）。
# 换词之前先拿到 GitHub 上搜一下，前几个不对口的就别加。单个大话题（shaders、isometric、sci-fi 等）里游戏和硬件太多，
# 所以多半配了第二个话题，或者用 -topic: 去掉。
NO_GAME = "-topic:game -topic:game-engine -topic:minecraft -topic:godot -topic:unity -topic:unreal-engine -topic:roguelike"
QUERIES = [
    ("topic:creative-coding", "gen", "main"),
    ("topic:generative-art -diffusion", "gen", "main"),
    ("topic:motion-graphics", "mg", "main"),
    ("topic:programmatic-video", "short", "main"),
    ("topic:animation-library", "mg", "main"),
    ("topic:remotion", "short", "main"),
    ("topic:manim", "math", "main"),
    ("topic:shaders topic:webgl", "shader", "main"),
    ("topic:shaders topic:creative-coding", "shader", "main"),
    ("topic:glsl topic:webgl", "shader", "main"),
    ("topic:wgsl topic:webgpu", "shader", "main"),
    ("topic:shadertoy", "shader", "main"),
    ("topic:raymarching", "shader", "main"),
    ("shader art in:description", "shader", "main"),
    ("toon shader in:description", "anime", "main"),
    ("topic:particles topic:webgl", "particle", "main"),
    ("topic:threejs topic:generative-art", "3d", "main"),
    ("topic:glitch-effect", "glitch", "main"),
    ("topic:hand-drawn", "hand", "main"),
    ("topic:live-coding", "live", "main"),
    ("topic:music-visualizer -topic:player -topic:music-player", "audio", "main"),
    ("topic:audio-visualizer -topic:player -topic:music-player", "audio", "main"),
    ("topic:ascii-art topic:animation", "ascii", "main"),
    ("topic:pixel-art topic:animation", "pixel", "main"),
    ("topic:svg-animation", "mg", "main"),
    ("topic:kinetic-typography", "type", "main"),
    ("topic:hyperframes", "mg", "agent"),
    ("topic:motion-graphics topic:claude-code", "mg", "agent"),
    ("topic:remotion topic:claude-code", "short", "agent"),
    ("\"motion graphics\" skill in:description", "mg", "agent"),
    ("\"explainer video\" code in:description", "short", "agent"),
    ("\"music video\" code in:description", "audio", "agent"),
    ("claude animation skill in:description", "mg", "agent"),
    ("claude skill motion in:description", "mg", "agent"),
    ("\"drawn in code\" in:description", "mg", "agent"),
    ("\"every frame\" code in:description", "mg", "agent"),
    ("纯代码 视频", "mg", "agent"),
    ("代码 动画 skill", "mg", "agent"),
    ("opus 视频", "mg", "agent"),
    ("liquid glass in:description", "liquid", "niche"),
    ("topic:pen-plotter", "plotter", "niche"),
    ("topic:axidraw", "plotter", "niche"),
    ("topic:dithering", "dither", "niche"),
    ("topic:halftone", "dither", "niche"),
    ("topic:risograph", "riso", "niche"),
    ("topic:oscilloscope topic:audio", "scope", "niche"),
    ("topic:cellular-automata -topic:agents -topic:llm", "alife", "niche"),
    ("topic:artificial-life -topic:agents -topic:llm -topic:ai-agents", "alife", "niche"),
    ("topic:l-systems", "alife", "niche"),
    (f"topic:procedural-generation {NO_GAME}", "procgen", "niche"),
    ("topic:wave-function-collapse", "procgen", "niche"),
    ("topic:fractal -language:PHP", "fractal", "niche"),
    ("strange attractor in:description", "fractal", "niche"),
    ("topic:isometric topic:threejs", "iso", "niche"),
    ("topic:isometric -topic:game -topic:game-engine -topic:rpg", "iso", "niche"),
    ("topic:sci-fi topic:ui", "scifi", "niche"),
    ("topic:hud topic:react", "scifi", "niche"),
    ("topic:map-animation", "map", "niche"),
    ("topic:demoscene -topic:emulator -topic:music-player", "demoscene", "niche"),
    ("topic:watercolor", "ink", "niche"),
    ("水墨 动画", "ink", "niche"),
    ("stroke order animation", "hanzi", "niche"),
    ("topic:handwriting topic:animation", "hanzi", "niche"),
    ("topic:falling-sand", "sand", "niche"),
    ("falling sand", "sand", "niche"),
    ("flow field particles in:description", "flow", "niche"),
    ("topic:fluid-simulation topic:webgpu", "flow", "niche"),
    ("vhs effect in:description", "vhs", "niche"),
    ("ntsc crt in:description", "vhs", "niche"),
    ("topic:crt-effect", "vhs", "niche"),
    ("topic:origami", "origami", "niche"),
    ("topic:papercraft", "origami", "niche"),
    ("low poly image in:description", "geo", "niche"),
    ("path tracer in:description", "raytrace", "niche"),
    ("topic:path-tracing topic:webgpu", "raytrace", "niche"),
    ("topic:threejs topic:space", "space", "niche"),
    ("\"solar system\" three.js in:description", "space", "niche"),
    ("galaxy shader in:description", "space", "niche"),
]

# 描述里出现这些词，多半是在用生成模型出画面，标出来提醒人工检查
WARN = ["stable diffusion", "diffusion", "sora", "veo", "kling", "seedance", "runway", "flux", "midjourney",
        "text-to-video", "image-to-video", "text-to-image", "comfyui", "blender", "生图", "视频模型", "文生视频"]

# 名字、简介或话题里有这些词的，多半不是做动画的，排到最后（只是往后排，不会去掉）。「生命游戏」Game of Life 不算游戏
DEMOTE = re.compile(
    r"\bgames?\b(?![ -]of[ -]life)|game[ -]?(engine|dev)|\b(rpg|roguelike|minecraft|godot|unity|unreal|laravel|lidar|comfyui"
    r"|firmware|g-?code|arduino|esp32|emulator|player|alternative|prompts|opus ?clip|clipper|desktop[ -]pet)\b|游戏|桌宠", re.I)


def api(url, method="GET", body=None):
    req = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body else None,
                                 headers={"Accept": "application/vnd.github+json", "User-Agent": "awesome-code-animation-discover",
                                          "Content-Type": "application/json",
                                          **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {})})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def search(q, min_stars, since):
    full = f"{q} stars:>={min_stars} pushed:>={since} archived:false"
    url = "https://api.github.com/search/repositories?" + urllib.parse.urlencode({"q": full, "sort": "stars", "per_page": 100})
    return api(url).get("items", [])


def main():
    known = {p["repo"].lower() for p in json.loads((ROOT / "data" / "projects.json").read_text(encoding="utf-8"))}
    known |= {e["repo"].lower() for e in json.loads((ROOT / "data" / "excluded.json").read_text(encoding="utf-8"))["excluded"]}
    since = (datetime.date.today() - datetime.timedelta(days=ACTIVE_DAYS)).isoformat()
    found = {}
    for q, style, tier in QUERIES:
        min_stars = {"main": MAIN_MIN_STARS_ACTIVE, "niche": NICHE_MIN_STARS_ACTIVE, "agent": AGENT_MIN_STARS_ACTIVE}[tier]
        try:
            items = search(q, min_stars, since)
        except Exception as e:  # 搜索偶尔限流，跳过这一条
            print(f"搜索失败：{q}（{e}）", file=sys.stderr)
            items = []
        for it in items:
            key = it["full_name"].lower()
            if key in known or key.split("/")[0] == REPO.split("/")[0].lower():  # 自己的仓库不用推荐
                continue
            entry = found.setdefault(key, {"repo": it["full_name"], "stars": it["stargazers_count"],
                                           "pushed": it["pushed_at"][:10], "desc": (it.get("description") or "").strip(),
                                           "styles": set(), "queries": [],
                                           # 星数过百却一个 fork 都没有，这种要先核对一下再看
                                           "fake": it["stargazers_count"] >= 100 and not it["forks_count"],
                                           "text": " ".join([it["full_name"], it.get("description") or "", *it.get("topics", [])])})
            entry["styles"].add(style)
            entry["queries"].append(q)
        time.sleep(2.1 if TOKEN else 6.5)  # 搜索接口的限额：带 token 每分钟 30 次，不带 10 次

    # 被多条搜索词命中的排前面，再按星数；像游戏、固件的，还有要先核对的，一律垫底
    for e in found.values():
        e["low"] = e["fake"] or bool(DEMOTE.search(e["text"]))
    cands = sorted(found.values(), key=lambda e: (e["low"], -len(e["queries"]), -e["stars"]))
    total = len(cands)
    # 各画风轮流出：先放每种的第一个，再放第二个，一种最多 PER_STYLE 个。命中几种画风的，算在眼下最少的那种里
    used = Counter()
    for e in cands:
        style = min(sorted(e["styles"]), key=lambda k: used[k])
        used[style] += 1
        e["turn"] = used[style]
    cands = sorted((e for e in cands if e["turn"] <= PER_STYLE), key=lambda e: (e["low"], e["turn"]))[:MAX_ROWS]
    lines = [
        f"自动整理于 {datetime.date.today().isoformat()}，共 {total} 个还没收录的候选"
        + (f"，按画风轮流列出 {len(cands)} 个，其余的等这些处理完再出现。" if total > len(cands) else "。"),
        "",
        "收录前请先看 README，确认画面由代码绘制或渲染，没有用视频或图像生成模型，也不靠 Blender 出画面。"
        "要收录的：按 CONTRIBUTING.md 加进 `data/projects.json`；确认不收的：写进 `data/excluded.json`，下周就不会再出现。",
        "",
        "| 收录？ | 项目 | 星数 | 最近提交 | 可能的画风 | 简介 |",
        "| :---: | --- | ---: | --- | --- | --- |",
    ]
    for e in cands:
        low = e["desc"].lower()
        warn = " ⚠️ 可能用到生成模型或 Blender" if any(w in low for w in WARN) else ""
        warn += " ⚠️ 星数过百但没有 fork，先核对一下" if e["fake"] else ""
        desc = e["desc"].replace("|", "\\|")[:140]
        # 画风后面带上是哪条搜索词找到的，哪条词总搜出不对口的，一眼能看出来
        style = "、".join(sorted(e["styles"])) + f"<br>`{re.sub(r' -[^ ]+', '', e['queries'][0])}`" + (f" 等 {len(e['queries'])} 条" if len(e["queries"]) > 1 else "")
        lines.append(f"| ☐ | [{e['repo']}](https://github.com/{e['repo']}) | {e['stars']} | {e['pushed']} | {style} | {desc}{warn} |")
    body = "\n".join(lines)

    if "--issue" not in sys.argv:
        print(body)
        return
    if not TOKEN:
        sys.exit("需要 GITHUB_TOKEN 才能创建 Issue")
    base = f"https://api.github.com/repos/{REPO}/issues"
    open_issues = api(base + "?state=open&per_page=100")
    existing = next((i for i in open_issues if i["title"] == ISSUE_TITLE and "pull_request" not in i), None)
    if existing:
        api(f"{base}/{existing['number']}", "PATCH", {"body": body})
        print(f"已更新 Issue #{existing['number']}，{len(cands)} 个候选")
    else:
        created = api(base, "POST", {"title": ISSUE_TITLE, "body": body})
        print(f"已创建 Issue #{created['number']}，{len(cands)} 个候选")


if __name__ == "__main__":
    main()
