"""Where things are, so the tools run from any folder on any computer.

FILMS  = the folder that holds _tools/, series.json and one folder per film (the parent of this file's folder).
SKILL  = the rangmanch skill folder (engine/ and scripts/).
CLI    = the AnimStudio YouTube CLI .csproj, used only to schedule and to read the channel.

Each is taken from, in order: an environment variable (KATHA_FILMS, RANGMANCH_SKILL, ANIMSTUDIO_YOUTUBE_CLI),
then FILMS/paths.local.json ({"rangmanch": "...", "youtube_cli": "..."}; per-computer, never committed),
then a guess: the rangmanch skill of the Keshav-AI-Skills checkout these tools sit in.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
FILMS = os.path.abspath(os.environ.get("KATHA_FILMS") or os.path.dirname(HERE)).replace("\\", "/")
_cfg_path = os.path.join(FILMS, "paths.local.json")
_cfg = json.load(open(_cfg_path, encoding="utf-8")) if os.path.exists(_cfg_path) else {}


def _repo_skill():
    d = HERE
    for _ in range(6):
        d = os.path.dirname(d)
        p = os.path.join(d, "skills", "rangmanch")
        if os.path.isdir(os.path.join(p, "engine")):
            return p
    return ""


SKILL = (os.environ.get("RANGMANCH_SKILL") or _cfg.get("rangmanch") or _repo_skill()).replace("\\", "/")
CLI = (os.environ.get("ANIMSTUDIO_YOUTUBE_CLI") or _cfg.get("youtube_cli") or "").replace("\\", "/")
if not SKILL:
    raise SystemExit("rangmanch skill not found: set RANGMANCH_SKILL or add \"rangmanch\" to " + _cfg_path)
