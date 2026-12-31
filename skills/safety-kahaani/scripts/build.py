"""
Render POV Safety series episodes.

    python build.py                 # all episodes
    python build.py ep02_phone_battery ep03_burn
"""
import sys

from engine import render_episode
from episodes import EPISODES

if __name__ == "__main__":
    wanted = set(sys.argv[1:])
    unknown = wanted - {e["slug"] for e in EPISODES}
    if unknown:
        sys.exit(f"Unknown episode slug(s): {', '.join(sorted(unknown))}")
    for ep in EPISODES:
        if not wanted or ep["slug"] in wanted:
            render_episode(ep)
