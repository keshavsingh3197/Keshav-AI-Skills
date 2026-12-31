"""Daily run for Raat Ki Kahaani, no timers needed. Run it once a day after 13:30 IST (when the voice and YouTube
limits reset). It reads longform_manifest.json and out/<slug>/ and says what to do; with --render it renders.

    python daily.py                 # plan: what to check + schedule, what to render next
    python daily.py --render 2      # voice + render the next 2 stories (lite model), in publish order

Scheduling stays a separate, explicit step after you have looked at out/<slug>/qa_sheet.png and thumb.jpg; this
prints the exact command for each rendered story. Standard library only.
"""
import argparse
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CHANNEL = "UC9k7WYGuPndYSpmdTUWr7eA"   # KESHAV ANIM FF (public channel id, not a secret)


def video_id(slug):
    p = os.path.join(HERE, "out", slug, "schedule_result.txt")
    if not os.path.exists(p):
        return None
    m = re.search(r'"videoId"\s*:\s*"([A-Za-z0-9_-]{6,20})"', open(p, encoding="utf-8", errors="replace").read())
    return m.group(1) if m else None


def state():
    man = json.load(open(os.path.join(HERE, "longform_manifest.json"), encoding="utf-8"))
    rows = []
    for s in sorted(man["stories"], key=lambda s: s.get("planned_ist", "")):
        slug = s["slug"]
        rendered = os.path.exists(os.path.join(HERE, "out", slug, "video.mp4"))
        vid = s.get("youtube_video_id") or video_id(slug)
        rows.append(dict(slug=slug, planned=s.get("planned_ist", ""), rendered=rendered, video_id=vid))
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--render", type=int, default=0, help="render this many of the next stories")
    a = ap.parse_args()
    rows = state()
    to_schedule = [r for r in rows if r["rendered"] and not r["video_id"]]
    to_render = [r for r in rows if not r["rendered"]]
    print(f"scheduled: {sum(1 for r in rows if r['video_id'])} of {len(rows)}")
    print("\n1) CHECK, then schedule (look at out/<slug>/qa_sheet.png + thumb.jpg first; ~6 uploads a day):")
    for r in to_schedule:
        print(f"   {r['slug']}  -> {r['planned'][:16]}")
        print(f"     dotnet run --no-build --project <AnimStudio.YouTubeCli> -- schedule --channel {CHANNEL} "
              f"--video out/{r['slug']}/video.mp4 --thumb out/{r['slug']}/thumb.jpg --meta out/{r['slug']}/schedule_meta.json "
              f"--publish-at {r['planned']} > out/{r['slug']}/schedule_result.txt")
    if not to_schedule:
        print("   nothing rendered and waiting")
    print("\n2) RENDER next (about 2 a day fit the lite voice quota):")
    for r in to_render[:4]:
        print(f"   {r['slug']}  (publishes {r['planned'][:10]})")
    if not to_render:
        print("   everything is rendered")
    print("\n3) then: python tracker.py --out <Keshav-AI-Skills>/projects/keshav-anim-ff  and commit")
    if a.render:
        env = dict(os.environ, POV_TTS_MODEL=os.environ.get("POV_TTS_MODEL", "gemini-3.8-flash-lite-tts"),
                   POV_TTS_LIMIT=os.environ.get("POV_TTS_LIMIT", "400"))
        for r in to_render[:a.render]:
            log = os.path.join(HERE, "out", r["slug"].split("_")[0] + "_render.log")
            print(f"\nrendering {r['slug']} -> {log}")
            with open(log, "w", encoding="utf-8") as f:
                code = subprocess.call([sys.executable, "-u", os.path.join(HERE, "longform.py"), r["slug"]],
                                       stdout=f, stderr=subprocess.STDOUT, env=env, cwd=HERE)
            print(f"  exit {code}" + ("" if code == 0 else " (see the log; quota failures resume next day, done lines are cached)"))
            if code != 0:
                return code
    return 0


if __name__ == "__main__":
    sys.exit(main())
