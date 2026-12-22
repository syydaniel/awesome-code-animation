#!/usr/bin/env python3
"""根据 data/ 里的数据生成 README、styles/、lists/（中英两版）和 docs/index.html。

用法：
    python scripts/build.py            # 生成文件
    python scripts/build.py --check    # 只检查生成结果是否和仓库里的一致（CI 用）
    python scripts/build.py --artifact # 把网页正文输出到标准输出
"""
import datetime
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rules import is_archive  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
REPO = "syydaniel/awesome-code-animation"
REPO_URL = f"https://github.com/{REPO}"
PAGES_URL = "https://syydaniel.github.io/awesome-code-animation/"
CJK = re.compile(r"[\u4e00-\u9fff]")


def page_url(anchor="", en=False):
    """网页版地址，带上语言，这样从哪个 README 点过去就是哪种语言。"""
    return f"{PAGES_URL}?lang={'en' if en else 'zh'}" + (f"#{anchor}" if anchor else "")


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


projects = load("projects.json")
styles = load("styles.json")
picks = load("picks.json")
meta = load("meta.json")
rel_data = load("relations.json")
showcase = load("showcase.json")["items"] if (DATA / "showcase.json").exists() else []
featured_raw = load("featured.json")["styles"] if (DATA / "featured.json").exists() else {}
channels_raw = load("channels.json")["channels"] if (DATA / "channels.json").exists() else []
UPDATED = meta["updated"]
SNAP = datetime.date.fromisoformat(UPDATED)
SMAP = {s["key"]: s for s in styles}
MAIN = [s for s in styles if s.get("zone") != "niche"]
NICHE = [s for s in styles if s.get("zone") == "niche"]
BYREPO = {p["repo"]: p for p in projects}
RTYPES = {t["key"]: t for t in rel_data["types"]}
# 分层（规则在 rules.py）：LIVE 近一年有更新，ARCHIVE 超过一年没更新。以上次刷新数据的日期为准，这样同一份数据每次生成结果都一样。
LIVE = [p for p in projects if not is_archive(p, SNAP)]
ARCHIVE = [p for p in projects if is_archive(p, SNAP)]
OLD = {p["repo"] for p in ARCHIVE}

for p in projects:
    for t in p["tags"]:
        if t not in SMAP:
            sys.exit(f"未知画风 {t!r}（{p['repo']}），请先在 data/styles.json 里定义")

relations, dropped = [], []
for r in rel_data["relations"]:
    if r["from"] in BYREPO and r["to"] in BYREPO and r["type"] in RTYPES:
        relations.append(r)
    else:
        dropped.append(r)
if dropped and "--quiet" not in sys.argv:
    for r in dropped:
        print(f"跳过关系 {r['from']} → {r['to']}：项目不在列表里或类型未定义", file=sys.stderr)


CORE_MAX = 6


def resolve_featured():
    """每种画风的核心：先用 data/featured.json 的名单，进了归档、不在收录里或没有这个画风标签的跳过；不足 3 个的，用星数最高的在更新项目补齐。"""
    out, bad = {}, []
    for st in styles:
        key = st["key"]
        picked = []
        for repo in featured_raw.get(key, []):
            p = BYREPO.get(repo)
            if not p or key not in p["tags"]:
                bad.append(f"{key}: {repo}")
            elif repo not in picked and repo not in OLD:
                picked.append(repo)
        if len(picked) < 3:
            pool = by_stars([p for p in LIVE if key in p["tags"] and p["repo"] not in picked])
            picked += [p["repo"] for p in pool[:3 - len(picked)]]
        out[key] = picked[:CORE_MAX]
    return out, bad


untranslated = [p["repo"] for p in projects if not p.get("desc_en")]
if untranslated and "--quiet" not in sys.argv:
    print(f"这些项目还没有英文说明（desc_en），英文版先用 GitHub 简介：{'、'.join(untranslated)}", file=sys.stderr)


def fmt_stars(n):
    if n >= 100_000:
        return f"{n / 1000:.0f}k"
    if n >= 1000:
        return f"{n / 1000:.1f}k".replace(".0k", "k")
    return str(n)


def month(p):
    """最近更新的年月。中间用不换行的连字符，窄表格里不会折成两行。"""
    return p["pushed_at"][:7].replace("-", "\u2011")


def by_stars(items):
    return sorted(items, key=lambda p: -p["stars"])


def resolve_latest():
    """「最新更新」窗口的两份名单。
    new：按收录日期（projects.json 的 added，没写的当作这次数据更新的日期）从新到旧，同一天收录的一批不拆开，
         凑够 24 个就停，最多 40 个；第一批（建仓时）的项目不算新收录。
    recent：最近有提交的活跃项目，按最近一次推送从新到旧，30 个。"""
    for p in projects:
        p.setdefault("added", UPDATED)
    first_day = min(p["added"] for p in projects)
    pool = sorted((p for p in LIVE if p["added"] > first_day), key=lambda p: (p["added"], p["stars"]), reverse=True)
    new, batches = [], []
    for day in sorted({p["added"] for p in pool}, reverse=True):
        if len(new) >= 24:
            break
        batch = [p for p in pool if p["added"] == day]
        batches.append({"date": day, "n": len(batch)})
        new += batch
    recent = sorted(LIVE, key=lambda p: (p["pushed_at"], p["stars"]), reverse=True)[:30]
    return {"date": UPDATED, "batches": batches, "new": [p["repo"] for p in new[:40]], "recent": [p["repo"] for p in recent]}


def resolve_channels():
    """特别通道（data/channels.json）：去掉没收录的和进了归档的项目，空的分组和通道不显示。"""
    out, bad = [], []
    for ch in channels_raw:
        groups = []
        for g in ch["groups"]:
            items = [it for it in g["items"] if it["repo"] in BYREPO and it["repo"] not in OLD]
            bad += [f"{ch['key']}: {it['repo']}" for it in g["items"] if it["repo"] not in BYREPO]
            if items:
                groups.append({**g, "items": items})
        if groups:
            out.append({**ch, "groups": groups})
    return out, bad


FEATURED, featured_bad = resolve_featured()
CORE = {r for v in FEATURED.values() for r in v} | {r for pk in picks for r in pk["projects"] if r in BYREPO and r not in OLD}
stale_picks = [r for pk in picks for r in pk["projects"] if r in OLD]
if stale_picks and "--quiet" not in sys.argv:
    print("data/picks.json 里这些项目已进归档，不再显示，请换成还在更新的：" + "、".join(stale_picks), file=sys.stderr)
LATEST = resolve_latest()
CHANNELS, channels_bad = resolve_channels()
if channels_bad and "--quiet" not in sys.argv:
    print("data/channels.json 里这些项目没收录，已跳过：" + "、".join(channels_bad), file=sys.stderr)
if featured_bad and "--quiet" not in sys.argv:
    print("data/featured.json 里这些项目没收录或缺少对应画风标签，已跳过：" + "、".join(featured_bad), file=sys.stderr)


def cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def link(p, en=False):
    name = (p.get("name_en") or p["name"]) if en else p["name"]
    return f"[{cell(name)}](https://github.com/{p['repo']})"


def badge(label, value, color):
    return f"![{label}](https://img.shields.io/badge/{quote(label)}-{quote(str(value).replace('-', '--'))}-{color})"


def in_style(key):
    """这种画风里还在更新的项目，按星数排。归档的不算在内。"""
    return by_stars([p for p in LIVE if key in p["tags"]])


def style_title(s):
    words = [w for w in s["en"].replace(",", " ").replace("&", " ").lower().split() if len(w) > 1]
    return s["name"] if any(w in s["name"].lower() for w in words) else f"{s['name']} · {s['en']}"


def swatch(key, en=False):
    """小样图：少数画了文字的样图有单独的英文版。"""
    if en and (ROOT / "assets" / "styles" / f"{key}.en.png").exists():
        return f"assets/styles/{key}.en.png"
    return f"assets/styles/{key}.png"


# ---------------------------------------------------------------- README 和分页（中英共用一套结构）
#
# README 只当入口：按目的挑、按画风挑、几张专题清单。项目表放在分页里，一页只讲一件事：
#   styles/<画风>.md      每种画风一页：核心 → 其他在更新的 → 让 AI 写代码的 → 能互相替换的
#   lists/*.md            专题清单：在更新的全部项目、AI 写代码出片、three.js 出片通道、项目关系、归档
# 超过一年没更新的项目只出现在 lists/archive.md 和关系图谱里（谁从谁演化而来，离不开老项目）。
# 英文版是同名的 .en.md。这两个目录整个由本脚本生成，不要手改。

PAGE_DIRS = ("styles", "lists")


class Lang:
    """一种语言的取词：T(中文, 英文)，以及按语言取项目字段。"""

    def __init__(self, en):
        self.en = en
        self.ext = ".en.md" if en else ".md"
        self.readme = "README.en.md" if en else "README.md"
        self.colon = ": " if en else "："
        self.sep = ", " if en else "、"

    def T(self, zh, en):
        return en if self.en else zh

    def style(self, key):
        return SMAP[key]["en" if self.en else "name"]

    def field(self, p, key):
        return (p.get(f"{key}_en") or p.get(key) or "") if self.en else (p.get(key) or "")

    def desc(self, p):
        return (p.get("desc_en") or p.get("gh_desc") or p["desc"]) if self.en else p["desc"]


ZH, EN_ = Lang(False), Lang(True)


def license_of(p, g):
    shown = g.field(p, "license_display") or p.get("license")
    return shown if shown and shown != "NOASSERTION" else g.T("见仓库", "See repo")


def project_rows(items, g, here=None, up="../"):
    """项目表。here 是当前画风，说明里只列它之外的画风。"""
    rows = [g.T("| 项目 | 能做什么 | 写法和许可证 | 星数 | 更新 |", "| Project | What it does | Written in, license | Stars | Updated |"),
            "| --- | --- | --- | ---: | --- |"]
    for p in items:
        sub = g.T("适合：", "Good for: ") + cell(g.field(p, "use"))
        others = [f"[{g.style(t)}]({up}styles/{t}{g.ext})" for t in p["tags"] if t != here]
        if others:
            sub += (g.T(" · 也在：", " · Also in: ") if here else g.T(" · 画风：", " · Styles: ")) + g.sep.join(others)
        desc = f"{cell(g.desc(p))}<br><sub>{sub}</sub>"
        if p.get("note"):
            desc += f"<br><sub>⚠️ {cell(g.field(p, 'note'))}</sub>"
        rows.append(f"| **{link(p, g.en)}** | {desc} | {cell(g.field(p, 'lang'))}<br><sub>{cell(license_of(p, g))}</sub> | {fmt_stars(p['stars'])} | {month(p)} |")
    return rows


def license_tip(g):
    return g.T("<sub>许可证写「见仓库」的，是 GitHub 没能自动识别，商用前请到仓库里核对原文。</sub>",
               "<sub>\"See repo\" means GitHub couldn't detect the license, so check the repository before commercial use.</sub>")


def crumbs(g, name):
    """分页顶部的导航：回图鉴、切语言。"""
    other = f"{name}{'.md' if g.en else '.en.md'}"
    return [f"[← {g.T('回到图鉴首页', 'Back to the list')}](../{g.readme}#index) · [{g.T('English', 'Chinese version')}]({other})", ""]


def neighbours(key):
    """相近的画风：和这种画风共用项目最多的三种。"""
    n = {}
    for p in in_style(key):
        for t in p["tags"]:
            if t != key:
                n[t] = n.get(t, 0) + 1
    order = [s["key"] for s in styles]
    return sorted(n, key=lambda t: (-n[t], order.index(t)))[:3]


def swaps_md(key, g):
    """这种画风里能互相替换、常一起用的项目，从 relations.json 里取。"""
    mine = {p["repo"] for p in in_style(key)}
    out = []
    for kind, title in (("alt", g.T("想换工具：这些可以互相替换", "Swapping tools: these can stand in for each other")),
                        ("pair", g.T("常放在一起用", "Often used together"))):
        rows = [r for r in relations if r["type"] == kind and r["from"] in mine and r["to"] in mine]  # mine 里只有在更新的
        if not rows:
            continue
        out += [f"## {title}", ""]
        for r in rows:
            note = g.field(r, "note")
            out.append(f"- {link(BYREPO[r['from']], g.en)} {'↔' if kind == 'alt' else '+'} {link(BYREPO[r['to']], g.en)}" + (f"{g.colon}{note}" if note else ""))
        out.append("")
    return out


def style_page(s, g):
    key, items = s["key"], in_style(s["key"])
    group = NICHE if s.get("zone") == "niche" else MAIN
    i = group.index(s)
    prev, nxt = group[i - 1], group[(i + 1) % len(group)]
    core = [BYREPO[r] for r in FEATURED[key]]
    rest = [p for p in items if p["repo"] not in FEATURED[key]]
    tools = [p for p in rest if not p.get("agent")]
    agents = [p for p in rest if p.get("agent")]
    old = [p for p in ARCHIVE if key in p["tags"]]
    near = neighbours(key)
    out = crumbs(g, key) + [
        f"# {s['en'] if g.en else style_title(s)}", "",
        f'<img src="../{swatch(key, g.en)}" alt="{g.style(key)}" width="420">', "",
        f"> {g.field(s, 'look')}", "",
        g.T(f"{len(items)} 个在更新的项目", f"{len(items)} active projects")
        + f" · [{g.T('在网页版里筛选这种画风', 'Filter this style on the web version')}]({PAGES_URL}?lang={'en' if g.en else 'zh'}&style={key}#table-sec)"
        + (g.T(" · 相近的画风：", " · Close to: ") + g.sep.join(f"[{g.style(t)}]({t}{g.ext})" for t in near) if near else ""), "",
        f"## {g.T('核心：先用这几个', 'Core: start with these')}", "", *project_rows(core, g, key), "",
    ]
    if tools:
        out += [f"## {g.T('其他在更新的工具', 'Other active tools')} · {len(tools)}", "", *project_rows(tools, g, key), ""]
    if agents:
        out += [f"## {g.T('让 AI 写代码的技能和作品', 'Skills and films where AI writes the code')} · {len(agents)}", "", *project_rows(agents, g, key), ""]
    out += [license_tip(g), ""] + swaps_md(key, g)
    if old:
        out += [f"## {g.T('归档', 'Archive')}", "",
                g.T(f"另有 {len(old)} 个超过一年没更新的，放在[归档](../lists/archive.md)里：", f"{len(old)} more with no update in over a year, kept in the [archive](../lists/archive.en.md): ")
                + g.sep.join(link(p, g.en) for p in by_stars(old)) + g.T("。", "."), ""]
    out += ["---", "",
            f"← [{g.style(prev['key'])}]({prev['key']}{g.ext}) · [{g.T('画风索引', 'Style index')}](../{g.readme}#index) · [{g.style(nxt['key'])}]({nxt['key']}{g.ext}) →", ""]
    return "\n".join(out)


def stand_ins(p):
    """归档项目的替代：关系数据里标了「同类」的、还在更新的项目，加上从它分出来或建在它上面的。"""
    out = []
    for r in relations:
        if r["type"] == "alt" and p["repo"] in (r["from"], r["to"]):
            out.append(r["to"] if r["from"] == p["repo"] else r["from"])
        elif r["type"] == "fork" and r["to"] == p["repo"]:
            out.append(r["from"])
    return [BYREPO[x] for x in dict.fromkeys(out) if x not in OLD][:3]


def archive_page(g):
    out = crumbs(g, "archive") + [
        f"# {g.T('归档', 'Archive')} · {len(ARCHIVE)}", "",
        g.T(f"这些项目超过一年没有新提交。归档只说明没人在维护，不代表不能用：有的早就写完了，有的是绕不开的经典。新开工建议先看[各画风的核心](../{g.readme}#index)，这里的留着查和学。",
            f"No commits here in over a year. That says nobody is maintaining them, not that they stopped working: some were simply finished, some are classics. For new work start with [each style's core](../{g.readme}#index), and keep this page for reference and study."), "",
        g.T("每周刷新时自动判断，哪个恢复更新了就会自动回到画风页。每个项目只列在它最主要的画风下面。",
            "This is worked out at every weekly refresh, and a project that starts moving again goes back to its style page by itself. Each project appears once, under its main style."), ""]
    for s in styles:
        items = by_stars([p for p in ARCHIVE if p["tags"][0] == s["key"]])
        if not items:
            continue
        out += [f"## {g.style(s['key'])}", "",
                g.T("| 项目 | 能做什么 | 星数 | 最后更新 | 还在更新的同类 |", "| Project | What it does | Stars | Last update | Active alternatives |"), "| --- | --- | ---: | --- | --- |"]
        for p in items:
            alt = g.sep.join(link(x, g.en) for x in stand_ins(p)) or f"[{g.T('看核心', 'See core')}](../styles/{s['key']}{g.ext})"
            out.append(f"| {link(p, g.en)} | {cell(g.desc(p))} | {fmt_stars(p['stars'])} | {month(p)} | {alt} |")
        out.append("")
    return "\n".join(out)


def all_page(g):
    out = crumbs(g, "all") + [
        f"# {g.T('在更新的全部项目', 'All active projects')} · {len(LIVE)}", "",
        g.T("近一年有更新的都在这里，按星数排序，**加粗**的是核心。想筛选、搜索，用", "Everything updated in the last year, sorted by stars. **Bold** marks core projects. To filter or search, use the ")
        + f"[{g.T('网页版的项目总表', 'table on the web version')}]({page_url('table-sec', g.en)})" + g.T("更方便。超过一年没更新的在[归档](archive.md)。", ". Anything older is in the [archive](archive.en.md)."), "",
        g.T("| 项目 | 星数 | 更新 | 画风 | 写法 | 许可证 |", "| Project | Stars | Updated | Styles | Written in | License |"),
        "| --- | ---: | --- | --- | --- | --- |"]
    for p in by_stars(LIVE):
        tags = g.sep.join(f"[{g.style(t)}](../styles/{t}{g.ext})" for t in p["tags"])
        name = f"**{link(p, g.en)}**" if p["repo"] in CORE else link(p, g.en)
        out.append(f"| {name} | {fmt_stars(p['stars'])} | {month(p)} | {tags} | {cell(g.field(p, 'lang'))} | {cell(license_of(p, g))} |")
    return "\n".join(out + ["", license_tip(g), ""])


def ai_page(g):
    items = by_stars([p for p in LIVE if p.get("agent")])
    core = [p for p in items if p["repo"] in CORE]
    rest = [p for p in items if p["repo"] not in CORE]
    return "\n".join(crumbs(g, "ai") + [
        f"# {g.T('让 AI 写代码出片', 'Films where AI writes the code')} · {len(items)}", "",
        g.T("这里的项目都是让 Claude、Opus 等 AI 编程助手写代码来出画面的：有装上就能用的技能，也有公开了源码的作品。画面仍然由代码渲染，不用视频或图像生成模型。",
            "Everything here has an AI coding agent such as Claude or Opus write the code that draws the picture. Some are skills you install, some are finished films with source. Frames are still rendered by code, without video or image generation models."), "",
        f"## {g.T('核心：先用这几个', 'Core: start with these')}", "", *project_rows(core, g), "",
        f"## {g.T('其他在更新的', 'Other active projects')} · {len(rest)}", "", *project_rows(rest, g), "", license_tip(g), ""])


def channels_page(g):
    out = crumbs(g, "threejs")
    for ch in CHANNELS:
        n = sum(len(gr["items"]) for gr in ch["groups"])
        out += [f"# ◆ {ch['en'] if g.en else ch['name']} · {n}", "", ch["look_en"] if g.en else ch["look"], "",
                g.T(f"网页版的 3D 转盘里有一扇对应的门，[点进去]({page_url(ch['key'])})是一条排着 {n} 张卡片的通道。",
                    f"On the web version this is a gate in the 3D carousel that opens into a tunnel of [{n} cards]({page_url(ch['key'], True)})."), ""]
        for gr in ch["groups"]:
            out += [f"## {gr['en'] if g.en else gr['name']}", "", gr["desc_en"] if g.en else gr["desc"], ""]
            for it in gr["items"]:
                p = BYREPO[it["repo"]]
                out.append(f"- **{link(p, g.en)}** ★ {fmt_stars(p['stars'])}{g.colon}{it['why_en'] if g.en else it['why']}")
            out.append("")
    return "\n".join(out)


def relations_page(g):
    graph = "assets/graph.en.png" if g.en and (ROOT / "assets" / "graph.en.png").exists() else "assets/graph.png"
    url = page_url("graph-sec", g.en)
    out = crumbs(g, "relations") + [
        f"# {g.T('关系图谱', 'Relationships')} · {len(relations)}", "",
        g.T("项目之间的演化、替代和扩展关系。", "How the projects relate: which grew out of which, and which are alternatives or extensions."), "",
        f"[![{g.T('关系图谱', 'Relationship graph')}](../{graph})]({url})", "",
        f"<sub>{g.T('标着「归档」的超过一年没更新，留在图里是因为后来的项目从它们长出来。点图打开可以拖动、缩放的图谱：箭头从源头指向从它演化出来的项目，点线是同类、常搭配和同一作者。', 'Projects marked archived have had no update in over a year; they stay because later ones grew out of them. Click for the interactive graph. Arrows point from a source to what grew out of it, and dotted lines mean similar, often paired, or same author.')}</sub>", "",
        g.T("| 我想…… | 看这一节 |", "| I want to… | Go to |"), "| --- | --- |"]
    wants = {"alt": g.T("换一个差不多的工具", "swap in a similar tool"), "plugin": g.T("给手上的工具加功能", "add features to a tool"),
             "uses": g.T("知道某个工具底下用什么渲染", "see what a tool renders with"), "pair": g.T("找能搭在一起用的", "find tools that work together"),
             "built_on": g.T("找建立在某个库上面的项目", "find projects built on a library")}
    used = [t for t in rel_data["types"] if any(r["type"] == t["key"] for r in relations)]
    name = lambda t: (t.get("name_en") if g.en else None) or t["name"]
    out += [f"| {wants[t['key']]} | [{name(t)}](#{t['key']}) |" for t in used if t["key"] in wants] + [""]
    for t in used:
        rows = [r for r in relations if r["type"] == t["key"]]
        out += [f'<a name="{t["key"]}"></a>', "", f"## {name(t)} · {len(rows)}", "", g.field(t, "desc"), "",
                g.T("| 项目 | 和谁 | 说明 |", "| Project | With | Note |"), "| --- | --- | --- |"]
        named = lambda repo: link(BYREPO[repo], g.en) + (g.T(" <sub>归档</sub>", " <sub>archived</sub>") if repo in OLD else "")
        out += [f"| {named(r['from'])} | {named(r['to'])} | {cell(g.field(r, 'note'))} |" for r in rows]
        out.append("")
    return "\n".join(out)


# ---- README

def index_cells(group, g, cols=3, names=3):
    """画风格子：样图、名字、最先看的几个核心项目。旧链接 README#math 会落到对应的格子上。"""
    def one(key, href, img, name, n, repos):
        first = " · ".join(f'<a href="https://github.com/{r}">{html.escape(g.field(BYREPO[r], "name"))}</a>' for r in repos[:names])
        return (f'<td align="center" valign="top" width="{100 // cols}%"><a name="{key}"></a><a href="{href}"><img src="{img}" alt="{html.escape(name)}" width="{810 // cols}"></a><br>'
                f'<b><a href="{href}">{html.escape(name)}</a></b> · {n}<br><sub>{first}</sub></td>')

    cells = [one(s["key"], f"styles/{s['key']}{g.ext}", swatch(s["key"], g.en), g.style(s["key"]), len(in_style(s["key"])), FEATURED[s["key"]]) for s in group]
    if group is MAIN:
        for ch in CHANNELS:  # 特别通道也占一格
            repos = [it["repo"] for gr in ch["groups"] for it in gr["items"]]
            cells.append(one(ch["key"], f"lists/{ch['key']}{g.ext}", f"assets/styles/{ch['key']}.png", "◆ " + (ch["en"] if g.en else ch["name"]), len(repos), repos))
    rows = ["<tr>" + "".join(cells[i:i + cols]) + "</tr>" for i in range(0, len(cells), cols)]
    return "\n".join(["<table>", *rows, "</table>"])


def picks_md(g):
    rows = [g.T("| 目的 | 先看这几个 | 完整清单 |", "| Goal | Start with | Full list |"), "| --- | --- | --- |"]
    for pk in picks:
        repos = [r for r in pk["projects"] if r in BYREPO and r not in OLD]
        named = {"ai": (g.T("AI 写代码出片", "AI writes the code"), f"lists/ai{g.ext}"), "niche": (g.T("小众画风", "Niche styles"), "#niche")}
        more = " · ".join(f"[{g.style(t)}](styles/{t}{g.ext})" if t in SMAP else "[{}]({})".format(*named[t]) for t in pk.get("more", []))
        rows.append(f"| **{g.field(pk, 'goal')}** | {' · '.join(link(BYREPO[r], g.en) for r in repos)} | {more} |")
    return "\n".join(rows)


def newest_md(g):
    """最近一批新收录。更早的在网页版的「最新更新」窗口里。"""
    if not LATEST["batches"]:
        return []
    b = LATEST["batches"][0]
    ps = [BYREPO[r] for r in LATEST["new"] if BYREPO[r]["added"] == b["date"]]
    shown = ps[:8]
    tail = g.T(f"，等 {b['n']} 个", f", {b['n']} in all") if b["n"] > len(shown) else ""
    return ['<a name="latest"></a>', "", g.T("## 最新收录", "## Latest additions"), "",
            f"**{b['date']}**{g.colon}" + " · ".join(link(p, g.en) for p in shown) + tail
            + f"。[更早的和最近有更新的]({page_url('latest')})" * (not g.en) + f". [Earlier additions and recent updates]({page_url('latest', True)})" * g.en, ""]


def showcase_short(g):
    if not showcase:
        return []
    out = ['<a name="showcase"></a>', "", g.T("## 用图鉴里的工具做的片子", "## Made with tools from this list"), ""]
    for it in showcase:
        cover = (it.get("readme_cover_en") if g.en else None) or it.get("readme_cover") or it.get("poster")
        watch = page_url("showcase", g.en)
        if cover:
            out += [f'<a href="{watch}"><img src="{cover}" alt="{html.escape(g.field(it, "title"))}" width="640"></a>', ""]
        links = [f"[▶ {g.T('看完整 MV（有声音）', 'Watch the full film, with sound')}]({watch})"] + [f"[{g.field(l, 'label')}]({l['url']})" for l in it.get("links", [])]
        out += [f"**{g.field(it, 'title')}**{g.colon}{g.field(it, 'desc')}", "", " · ".join(links), ""]
    return out


RELATED = [
    ("创意编程", "Creative coding", [
        ("terkelg/awesome-creative-coding", "创意编程资源大全，覆盖教程、书籍和工具（英文）", "tutorials, books and tools for creative coding"),
        ("beardicus/awesome-plotters", "绘图仪相关的代码和资源", "code and resources for pen plotters"),
        ("jasonwebb/morphogenesis-resources", "用代码「长出」形态的资料大全：反应扩散、差异生长、黏菌、L 系统", "growing forms with code: reaction-diffusion, differential growth, slime molds, L-systems"),
        ("psykon/awesome-demoscene", "Demoscene 的工具、代码和资料", "demoscene tools, code and reading"),
        ("vanrez-nez/awesome-glsl", "学习 GLSL 着色器的资源合集", "resources for learning GLSL shaders"),
        ("QianMo/Awesome-Unity-Shader", "浅墨整理的炫酷 Unity 着色器合集（中文）", "a collection of striking Unity shaders, in Chinese"),
        ("ManimCommunity/awesome-manim", "用 Manim 做视频的作者名单", "people who make videos with Manim")]),
    ("Claude / Opus 作品和提示词（少数作品用了 Blender 或生成模型，请自行甄别）", "Claude / Opus films and prompts (a few use Blender or generation models, so check first)", [
        ("yihui-dev/awesome-opus5-5-videos", "用 Claude Opus 5.5 做出的视频和背后的提示词", "videos made with Claude Opus 5.5 and the prompts behind them"),
        ("joeseesun/opus-video-prompts", "中文整理的 Opus 5.5 代码视频案例和可复制的提示词", "Opus 5.5 code-video examples and copyable prompts, in Chinese"),
        ("athemeroy/awesome-claude-5-5-videos", "标注了来源和模型的 Claude 5.5 视频工作流", "Claude 5.5 video workflows with source and model noted"),
        ("zhuyansen/awesome-opus-5.5-video", "Opus 5.5 做的视频、动态图形、3D 场景和游戏", "videos, motion graphics, 3D scenes and games made with Opus 5.5"),
        ("opusvideo/awesome-claude-video", "Claude Opus 5.5 视频和动画合集", "Claude Opus 5.5 videos and animation"),
        ("fengyiqicoder/awesome-fable-5.2", "用 Claude Fable 5.2 做的游戏、3D 世界和网页，能直接打开", "games, 3D worlds and web pages made with Claude Fable 5.2 that you can open"),
        ("guanmo-ai/awesome-ai-motion", "动效和创意视频，附源码、提示词和制作过程（中文）", "motion design and creative video with source, prompts and making-of notes, in Chinese")]),
    ("AI 做视频的技能（部分会调用生成模型，和这里的收录标准不同）", "AI video skills (some call generation models, so their rules differ)", [
        ("zhuyansen/awesome-claude-video-skills", "让编程助手做视频的技能合集", "skills that let coding agents make videos"),
        ("frankxai/awesome-motion-design-agent-skills", "动效设计方向的 AI 技能合集", "AI skills for motion design")]),
]


def readme_md(g):
    T = g.T
    agent = sum(1 for p in LIVE if p.get("agent"))
    art = f"https://raw.githubusercontent.com/syydaniel/syydaniel/main/assets/awesome-code-animation{'-en' if g.en else ''}"  # 横幅和主页共用，在 syydaniel 仓库里画
    channel_n = sum(len(gr["items"]) for ch in CHANNELS for gr in ch["groups"])
    title = T("代码画风图鉴 · Awesome Code Animation", "Awesome Code Animation")
    out = [
        '<div align="center">', "",
        f'<a href="{page_url(en=g.en)}"><picture><source media="(prefers-color-scheme: dark)" srcset="{art}-dark.svg"><img src="{art}-light.svg" alt="{title}" width="100%"></picture></a>', "",
        f"# {title}", "",
        T("能用代码做动画和 MV 的开源项目，我收集了一份，按画风分好了。",
          "Open-source projects for making animations and music videos with code, sorted by visual style."), "",
        T(f"一共 {len(styles)} 种画风。每种里我最推荐的几个叫「核心」，排在最前面，一年没更新的会挪到归档。",
          f"There are {len(styles)} styles. My picks in each one are marked as core and come first. Anything without an update for a year moves to the archive."), "",
        " ".join([
            "[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)",
            f"[![GitHub Stars](https://img.shields.io/github/stars/{REPO}?style=social)]({REPO_URL})",
            badge(T("核心", "core"), len(CORE), "BD3620"),
            badge(T("近一年有更新", "active"), len(LIVE), "1E8A4B"),
            badge(T("归档", "archive"), len(ARCHIVE), "8A8F98"),
            badge(T("数据更新", "updated"), UPDATED, "5B6273"),
        ]), "",
        f"**[{T('打开网页版', 'Open the web version')}]({page_url(en=g.en)})** · [{T('English', 'Chinese version')}]({'README.md' if g.en else 'README.en.md'}) · [{T('推荐项目', 'Suggest a project')}]({REPO_URL}/issues/new/choose)", "",
        "</div>", "",
        '<a name="picks"></a>', "", T("## 按目的挑", "## Start from your goal"), "", picks_md(g), "",
        T(f"想直接搜关键词，或者只看某种编程语言的，网页版里有[一张总表]({page_url('table-sec')})。", f"To search by keyword or filter by language, use the [table on the web version]({page_url('table-sec', True)})."), "",
        '<a name="index"></a>', "", T("## 看图挑画风", "## Browse styles by picture"), "",
        T("想要的那种画面叫不出名字也没关系，看图找就行，样图都是用代码画的。名字后面的数字，是这种画风里还在更新的项目有多少个。",
          "Can't name it? Go by the picture. Each page opens with that style's core projects, then the other active ones. The number counts active projects, and every thumbnail is drawn with code."), "",
        T(f"### 主流画风 · {len(MAIN)} 种", f"### Main styles · {len(MAIN)}"), "", index_cells(MAIN, g), "",
        '<a name="niche"></a>', "", T(f"### 小众画风 · {len(NICHE)} 种", f"### Niche styles · {len(NICHE)}"), "",
        T("做的人少一些，所以门槛低，有 20 颗星就收。主流画风要 200 颗。", "Less common styles, so the bar is lower: 20 stars here, 200 for the main styles."), "",
        index_cells(NICHE, g, 4, 2), "",
        '<a name="relations"></a><a name="all"></a><a name="archive"></a>', "", T("## 专题清单", "## Lists by topic"), "",
        T("| 清单 | 里面是什么 |", "| List | What's inside |"), "| --- | --- |",
        T(f"| [让 AI 写代码出片](lists/ai.md) · {agent} | 让 Claude Code 这类 AI 编程助手写代码来出画面的技能和作品 |",
          f"| [AI writes the code](lists/ai.en.md) · {agent} | Skills and films where coding agents such as Claude Code write the code |"),
        T(f"| [three.js 出片通道](lists/threejs.md) · {channel_n} | 把 three.js 场景变成视频：出片管线、AI 技能、镜头特效 |",
          f"| [three.js films](lists/threejs.en.md) · {channel_n} | Turning three.js scenes into video: pipelines, AI skills, effects |"),
        T(f"| [关系图谱](lists/relations.md) · {len(relations)} | 项目之间的关系：替代、插件、演化 |",
          f"| [Relationships](lists/relations.en.md) · {len(relations)} | How the projects relate: alternatives, plugins and successors |"),
        T(f"| [在更新的全部项目](lists/all.md) · {len(LIVE)} | 一张表，按星数排序，核心加粗 |", f"| [All active projects](lists/all.en.md) · {len(LIVE)} | One table sorted by stars, core in bold |"),
        T(f"| [归档](lists/archive.md) · {len(ARCHIVE)} | 超过一年没更新的经典和老项目，附还在更新的同类 |", f"| [Archive](lists/archive.en.md) · {len(ARCHIVE)} | Classics and older projects with no update in over a year, with active alternatives |"), "",
        *newest_md(g),
        *showcase_short(g),
        '<a name="rules"></a>', "", T("## 收录标准", "## What gets listed"), "",
        T("画面得是代码画出来的。靠视频模型、图像模型出画面的没有收，用 Blender 这类 3D 软件渲染的也没有收。有的项目带着可选的生成功能，我会在说明里写一句。",
          "Frames must be drawn or rendered by code. Projects that make their pictures with video or image generation models aren't listed, and neither are ones that render through Blender or other 3D apps. Optional generation features are noted on the entry."), "",
        T("| 分层 | 怎么算 |", "| Tier | How it works |"), "| --- | --- |",
        T(f"| **核心** | 人工挑选，每种画风最多 {CORE_MAX} 个，并且近一年有更新 |", f"| **Core** | Hand-picked, up to {CORE_MAX} per style, and updated within the last year |"),
        T("| **在更新** | 近一年有更新。主流画风 200 星以上，让 AI 写代码出片的 50 星以上，小众画风 20 星以上 |",
          "| **Active** | Updated within the last year, with 200+ stars for main styles, 50+ where AI writes the code, and 20+ for niche styles |"),
        T("| **归档** | 超过一年没更新，或者仓库已被作者归档。恢复更新会自动回来 |", "| **Archive** | No update in over a year, or archived by its author. Comes back by itself when updates resume |"), "",
        T("星数和分层每周一自动刷新。看过但没收的，连同原因记在 [`data/excluded.json`](data/excluded.json)。",
          "Stars and tiers refresh every Monday. Projects we looked at and left out are in [`data/excluded.json`](data/excluded.json), with reasons in Chinese."), "",
        T("## 参与", "## Contributing"), "",
        T(f"看到好的项目，[提个 Issue]({REPO_URL}/issues/new/choose) 告诉我就行，自己写的也可以。想直接改数据的话看 [CONTRIBUTING.md](CONTRIBUTING.md)。这一页、`styles/`、`lists/` 和网页都是 `python scripts/build.py` 生成的，手改的下次会被盖掉。",
          f"Found a good project? [Open an issue]({REPO_URL}/issues/new/choose). To edit the data yourself, see [CONTRIBUTING.en.md](CONTRIBUTING.en.md). The READMEs, `styles/`, `lists/` and the web page are generated by `python scripts/build.py`, so please don't edit them by hand."), "",
        T(f"用得上的话点个 [⭐ Star]({REPO_URL})，下次好找。", f"If it helped, a [⭐ star]({REPO_URL}) makes it easier to find again, for you and for others."), "",
        T("<details><summary><b>相关合集</b></summary>", "<details><summary><b>Related lists</b></summary>"), "",
    ]
    for zh, en, items in RELATED:
        out += [f"**{T(zh, en)}**", ""] + [f"- [{r.split('/')[1]}](https://github.com/{r}){g.colon}{T(a, b)}" for r, a, b in items] + [""]
    out += [
        "</details>", "",
        "## Star History", "",
        f"[![Star History Chart](https://api.star-history.com/svg?repos={REPO}&type=Date)](https://star-history.com/#{REPO}&Date)", "",
        T("## 许可", "## License"), "",
        T("这份整理是 [CC0 1.0](LICENSE)，随便用。`docs/showcase/` 里的作品归各自的作者，每个项目的许可看它自己的仓库。",
          "The curation is released under [CC0 1.0](LICENSE) and is free to use. Works in `docs/showcase/` stay with their authors. Each project keeps its own license."), "",
    ]
    return "\n".join(out)


def markdown_outputs():
    """全部 Markdown 产物：{路径: 内容}。"""
    out = {}
    for g in (ZH, EN_):
        out[ROOT / g.readme] = readme_md(g)
        for s in styles:
            out[ROOT / "styles" / f"{s['key']}{g.ext}"] = style_page(s, g)
        for name, fn in (("all", all_page), ("archive", archive_page), ("ai", ai_page), ("threejs", channels_page), ("relations", relations_page)):
            out[ROOT / "lists" / f"{name}{g.ext}"] = fn(g)
    return out


# ---------------------------------------------------------------- web page

def page_showcase(standalone):
    """网页版用的作品数据：docs/ 下的文件改成相对网页的路径；在 artifact 里改用线上地址。"""
    items = []
    for it in showcase:
        x = dict(it)
        x.pop("readme_cover", None)  # 只给 README 用
        x.pop("readme_cover_en", None)
        for k in ("video", "poster", "poster_en"):
            if x.get(k):
                rel = x[k][5:] if x[k].startswith("docs/") else x[k]
                x[k] = rel
        if not standalone:
            # artifact 页面不能加载外站的图片和视频：封面内嵌成 data URI，视频改成去网页版观看
            x.pop("video", None)
            x.pop("bilibili", None)
            for k in ("poster", "poster_en"):
                src = ROOT / it.get(k, "")
                if it.get(k) and src.is_file():
                    import base64, mimetypes
                    mime = mimetypes.guess_type(src.name)[0] or "image/jpeg"
                    x[k] = f"data:{mime};base64," + base64.b64encode(src.read_bytes()).decode()
        x["watch"] = PAGES_URL + "#showcase"
        items.append(x)
    return items


def page(standalone=True):
    tpl = (ROOT / "site" / "template.html").read_text(encoding="utf-8")
    dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
    def slim(p):
        x = {k: v for k, v in p.items() if k != "gh_desc"}
        # 还没翻译的新项目，英文版先用 GitHub 简介
        if not x.get("desc_en") and p.get("gh_desc") and not CJK.search(p["gh_desc"]):
            x["desc_en"] = p["gh_desc"]
        x["tier"] = "archive" if p["repo"] in OLD else "core" if p["repo"] in CORE else "live"
        return x

    body = (tpl.replace("__PROJECTS__", dump([slim(p) for p in projects]))
               .replace("__STYLES__", dump(styles))
               .replace("__PICKS__", dump(picks))
               .replace("__RELATIONS__", dump(relations))
               .replace("__RELTYPES__", dump(rel_data["types"]))
               .replace("__SHOWCASE__", dump(page_showcase(standalone)))
               .replace("__FEATURED__", dump(FEATURED))
               .replace("__LATEST__", dump(LATEST))
               .replace("__CHANNELS__", dump(CHANNELS))
               .replace("__DATE__", UPDATED)
               .replace("__PAGES_URL__", PAGES_URL)
               .replace("__REPO_URL__", REPO_URL))
    # 3D 入口的脚本单独放在 site/gateway.js，生成时原样嵌进页面（最后替换，避免它被上面的占位符误伤）
    body = body.replace("/*__GATEWAY__*/", (ROOT / "site" / "gateway.js").read_text(encoding="utf-8"))
    if not standalone:
        return body
    head, sep, rest = body.partition("<style>")
    return ("<!doctype html>\n<html lang=\"zh-CN\">\n<head>\n<meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1, viewport-fit=cover\">\n"
            + head + sep + rest.replace("</style>", "</style>\n</head>\n<body>", 1)
            + "\n</body>\n</html>\n")


def main():
    if "--artifact" in sys.argv:
        print(page(standalone=False))
        return
    pages = markdown_outputs()
    outputs = {**pages, ROOT / "docs" / "index.html": page()}
    # styles/ 和 lists/ 整个由脚本生成：画风改名或删掉以后，旧的那一页也要跟着删。
    orphans = [f for d in PAGE_DIRS for f in sorted((ROOT / d).glob("*.md")) if f not in outputs]
    # 英文版只放英文：*.en.md 里出现中文或全角标点就算失败。
    leftovers = [f"{path.name}: {line[:100]}" for path, text in pages.items() if path.name.endswith(".en.md")
                 for line in text.splitlines() if CJK.search(line) or re.search(r"[\uff00-\uffef\u3000-\u303f]", line)]
    if leftovers:
        print("英文版还有中文：", *leftovers[:8], sep="\n  ", file=sys.stderr)
        if "--check" in sys.argv:
            sys.exit(1)
    if "--check" in sys.argv:
        stale = [str(p.relative_to(ROOT)) for p, text in outputs.items()
                 if not p.exists() or p.read_text(encoding="utf-8") != text] + [str(p.relative_to(ROOT)) for p in orphans]
        if stale:
            sys.exit("这些文件需要重新生成，请运行 python scripts/build.py：" + "、".join(stale))
        print("生成结果是最新的。")
        return
    for path, text in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    for f in orphans:
        f.unlink()
    print(f"已生成 README、{len(styles)} 页画风和专题清单（中英两版）、docs/index.html：核心 {len(CORE)}，在更新 {len(LIVE)}，归档 {len(ARCHIVE)}；"
          f"{len(MAIN)} 种主流画风 + {len(NICHE)} 种小众画风，{len(relations)} 条项目关系。")


if __name__ == "__main__":
    main()
