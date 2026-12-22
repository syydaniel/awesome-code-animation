"""收录标准和分层，build.py、update_stats.py、discover.py 共用。

三层：核心（data/featured.json 里点名、并且近一年有更新）、在更新（近一年有更新）、归档（超过一年没更新，或仓库已被作者归档）。
分层每次生成时现算，不写进数据：项目恢复更新，下一次刷新就自动从归档回来。
"""
import datetime
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STYLES = json.loads((ROOT / "data" / "styles.json").read_text(encoding="utf-8"))
# 小众画风区用放宽后的门槛；让 Claude / Opus 等 AI 编程助手写代码出片的项目（agent 标记）也放宽
NICHE = {s["key"] for s in STYLES if s.get("zone") == "niche"}

MAIN_MIN_STARS_ACTIVE = 200
NICHE_MIN_STARS_ACTIVE = 20
AGENT_MIN_STARS_ACTIVE = 50
ACTIVE_DAYS = 365


def days_since(pushed_at, today=None):
    today = today or datetime.date.today()
    return (today - datetime.date.fromisoformat(pushed_at[:10])).days


def is_archive(p, today=None):
    """该不该放进归档：仓库被作者归档，或超过一年没有新提交。"""
    return bool(p.get("archived")) or days_since(p["pushed_at"], today) > ACTIVE_DAYS


def min_stars(tags, agent=False):
    """星数门槛：小众画风最低，让 AI 写代码出片的居中，主流画风最高。"""
    if set(tags) & NICHE:
        return NICHE_MIN_STARS_ACTIVE
    return AGENT_MIN_STARS_ACTIVE if agent else MAIN_MIN_STARS_ACTIVE
