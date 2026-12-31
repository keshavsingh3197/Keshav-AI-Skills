"""Write storyboards/<slug>.md from a story in stories.py, and optionally queue it in longform_manifest.json.

    python storyboard.py rk24_gas_ki_badboo [--queue 2027-01-25]
    python storyboard.py --topics            # list every story's concept (read this before inventing a new one)

Every story must be a new concept. Before writing, the story is compared with all others: its main topic (first SEO
tag) must be new, and it may share at most one specific tag with any one story (tags used across the whole library, like
'1930 helpline' or 'first aid hindi', do not count). A clash stops the command; --allow-similar overrides it only when
the owner has agreed to a deliberate sequel.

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


GENERIC_AT = 3  # a tag used by this many stories or more says nothing about the concept


def tag_use(all_stories):
    use = {}
    for st in all_stories:
        for t in set(st["seo"]["tags"]):
            use[t] = use.get(t, 0) + 1
    return use


def clashes(st, all_stories):
    """Other stories this one repeats: same main topic, or two or more shared specific tags."""
    use = tag_use(all_stories)
    mine = {t for t in st["seo"]["tags"] if use.get(t, 0) < GENERIC_AT}
    out = []
    for o in all_stories:
        if o["slug"] == st["slug"]:
            continue
        same_main = o["seo"]["tags"][0] == st["seo"]["tags"][0]
        shared = sorted(mine & {t for t in o["seo"]["tags"] if use.get(t, 0) < GENERIC_AT})
        if same_main or len(shared) >= 2:
            out.append((o["slug"], "same main topic" if same_main else "shares " + ", ".join(shared)))
    return out


def topics(all_stories):
    for st in all_stories:
        print(f'{st["slug"][:4].upper()}  {st["seo"]["tags"][0]:<30} {st["seo"]["title"].split(" | ")[0]}')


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
    ap.add_argument("slug", nargs="?")
    ap.add_argument("--topics", action="store_true", help="list every story's concept and exit")
    ap.add_argument("--allow-similar", action="store_true", help="owner agreed to a deliberate sequel")
    ap.add_argument("--queue", metavar="YYYY-MM-DD", help="add to longform_manifest.json at 21:00 IST on this date")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # titles carry emoji; Windows consoles default to cp1252
    import stories
    if a.topics:
        topics(stories.STORIES)
        return
    if not a.slug:
        ap.error("give a slug, or --topics")
    st = next((s for s in stories.STORIES if s["slug"] == a.slug), None)
    if st is None:
        sys.exit(f"no story with slug {a.slug!r} in stories.py")
    found = clashes(st, stories.STORIES)
    if found and not a.allow_similar:
        sys.exit("not a new concept; it repeats: " + "; ".join(f"{o} ({why})" for o, why in found)
                 + "\nChange the story (python storyboard.py --topics lists what exists) or pass --allow-similar.")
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
