"""Write storyboards/<slug>.md from a story in stories.py, and optionally queue it in longform_manifest.json.

    python storyboard.py rk24_gas_ki_badboo [--queue 2027-01-25]

Standard library only (imports stories.py for the data)."""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def place(sc):
    if sc["kind"] in ("choice", "steps"):
        return sc["kind"]
    return next((l[1] for l in sc.get("layers", []) if l[0] == "bg"), "")


def markdown(st):
    title = st["seo"]["title"].split(" | ")[0]
    out = [f'# Storyboard — Raat Ki Kahaani: "{title}"', "",
           "**Channel:** KESHAV ANIM FF (@keshav-anim-ff) · 21:00 IST slot. **Format:** long video, 16:9, about 3 min.",
           "Voices: Gemini TTS (lite); narrator only for the questions and the lesson. Sound: real recordings from `sfx/`.", "",
           "| # | Place | Beat | Dialogue (captions) | Sound cues |", "|---|---|---|---|---|"]
    for i, sc in enumerate(st["scenes"], 1):
        beat = ""
        if sc["kind"] == "choice":
            beat = f'**Choice**: A {sc["a"][0]} · B {sc["b"][0]}'
        elif sc["kind"] == "steps":
            beat = "Lesson card: " + " · ".join(sc["steps"])
        talk = " · ".join(f'{l[1] or "Narrator"}: "{" ".join(l[3])}"' for l in sc["lines"])
        fx = ", ".join(f[0] for f in sc.get("fx", []))
        out.append(f"| {i} | {place(sc)} | {beat} | {talk} | {fx} |")
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("slug")
    ap.add_argument("--queue", metavar="YYYY-MM-DD", help="add to longform_manifest.json at 21:00 IST on this date")
    a = ap.parse_args()
    import stories
    st = next((s for s in stories.STORIES if s["slug"] == a.slug), None)
    if st is None:
        sys.exit(f"no story with slug {a.slug!r} in stories.py")
    os.makedirs(os.path.join(HERE, "storyboards"), exist_ok=True)
    path = os.path.join(HERE, "storyboards", a.slug + ".md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(markdown(st))
    print("storyboard ->", path)
    if a.queue:
        mp = os.path.join(HERE, "longform_manifest.json")
        m = json.load(open(mp, encoding="utf-8"))
        if any(s["slug"] == a.slug for s in m["stories"]):
            print("already queued")
        else:
            m["stories"].append(dict(slug=a.slug, planned_ist=f"{a.queue}T21:00:00+05:30", voice_model="gemini-3.8-flash-lite-tts"))
            json.dump(m, open(mp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
            print("queued for", a.queue)


if __name__ == "__main__":
    main()
