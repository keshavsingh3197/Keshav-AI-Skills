"""Where things live. Every script imports this, so a new computer only needs these three values right.

Defaults assume the side-by-side checkout (D:/GITHUB/Keshav-AI-Skills next to D:/GITHUB/Keshav-AnimStudio-AI).
Override any of them with environment variables, or put them in an uncommitted comedy.local.json next to this file:
  {"pack": "...mrnaveen-2d", "animstudio": "...Keshav-AnimStudio-AI"}
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)                                   # skills/viral-2d-comedy
REPO = os.path.dirname(os.path.dirname(SKILL))                  # Keshav-AI-Skills
_local = os.path.join(HERE, "comedy.local.json")
_cfg = json.load(open(_local, encoding="utf-8")) if os.path.exists(_local) else {}

ANIMSTUDIO = os.environ.get("COMEDY_ANIMSTUDIO") or _cfg.get("animstudio") or os.path.join(os.path.dirname(REPO), "Keshav-AnimStudio-AI")
PACK = os.environ.get("COMEDY_PACK") or _cfg.get("pack") or os.path.join(ANIMSTUDIO, "storage", "channel-packs", "mrnaveen-2d")
EPISODES = os.path.join(PACK, "episodes")
TOOLS = os.path.join(PACK, "tools")                             # schedule_*.ps1 + PENDING_UPLOADS.md
FACTORY = os.path.join(SKILL, "renderer")  # versioned renderer + audio prep (was AnimStudio .agent/skills/viral-2d-comedy-factory, untracked there)
SPECS = os.path.join(SKILL, "specs")
POOL = os.path.join(SKILL, "source_pool")
SFX = os.path.join(REPO, "skills", "rangmanch", "assets", "sfx")
SFX_INDIAN = os.path.join(REPO, "skills", "rangmanch", "assets", "indian")
SFX_COMEDY = os.path.join(SKILL, "assets", "sfx")               # real CC0 comedy recordings (boing, slap, laugh...)
PROJECT = os.path.join(REPO, "projects", "viral-2d-comedy")
SHEETS = os.path.join(SKILL, "_sheets")                         # contact sheets for checking (gitignored)
