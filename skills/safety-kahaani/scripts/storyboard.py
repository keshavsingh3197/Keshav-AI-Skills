"""Write storyboards/<slug>.md from a story in stories.py, and optionally queue it in longform_manifest.json.

    python storyboard.py rk24_gas_ki_badboo [--queue 2027-01-25]
    python storyboard.py --topics            # list every story's concept (read this before inventing a new one)
    python storyboard.py --check [slug]      # script-craft + pacing warnings (hook, narrator, slow scenes, same place)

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


LINE_PX = 1500   # caption wrap width in longform.caption (Arial Black 44): one line reads in a glance, two do not
MAX_CHUNKS = 4   # caption chunks in one story speech before it starts to sound like a lecture


def _width():
    """Pixel width of a caption line, measured with the renderer's font; falls back to ~27 px a character."""
    try:
        from PIL import ImageFont
        f = ImageFont.truetype("ariblk.ttf", 44)
        return f.getlength
    except Exception:
        return lambda text: 27 * len(text)


def split_caption(prefix, chunk, width, limit=LINE_PX):
    """Split a caption chunk that would wrap (prefix = 'Speaker: ') into one-line pieces, at the break nearest the middle:
    after , ? ! ... first, else at a space. Timing stays right because the renderer times chunks by length."""
    if width(prefix + chunk) <= limit or " " not in chunk.strip():
        return [chunk]
    words = chunk.split(" ")
    mid = len(chunk) / 2
    best = None
    for k in range(1, len(words)):
        left = " ".join(words[:k])
        score = abs(len(left) - mid) - (25 if left.rstrip().endswith((",", "?", "!", "...", "…", ".")) else 0)
        if best is None or score < best[0]:
            best = (score, k)
    k = best[1]
    return (split_caption(prefix, " ".join(words[:k]), width, limit)
            + split_caption(prefix, " ".join(words[k:]), width, limit))


def fit_captions(scenes, width=None):
    """Split every caption chunk that would wrap to two lines. Changes captions only; the spoken text is untouched."""
    width = width or _width()
    n = 0
    for s in scenes:
        new = []
        for l in s.get("lines", []):
            pre = (l[1] + ": ") if l[1] else ""
            parts = [p for c in l[3] for p in split_caption(pre, c, width)]
            n += len(parts) - len(l[3])
            new.append(tuple(l[:3]) + (parts,) + tuple(l[4:]))
        if new:
            s["lines"] = new
    return n


CHARS_PER_S = 11.0  # Hindi speech rate measured on RK-05..11 renders
SLOW_SCENE_S = 28   # a story scene longer than this feels static: split it, move the camera, or add a reveal
MAX_STORY_S = 660   # about 11 minutes, the owner's ceiling ("up to 10 minutes")


def est_scene(sc):
    """Estimated seconds of one scene, same formula the renderer uses (speech + gaps + hold)."""
    return sum(len(l[2]) / CHARS_PER_S + sc.get("gap", 0.25) for l in sc.get("lines", [])) + sc.get("hold", 0) + 0.65


def est_story(st):
    return sum(est_scene(sc) for sc in st["scenes"])


def pacing(st):
    """Boredom warnings: slow scenes, the same picture too long, too few decisions for the length."""
    out, scenes = [], st["scenes"]
    run, last = 0, None
    for i, sc in enumerate(scenes, 1):
        if sc["kind"] == "story":
            sec = est_scene(sc)
            if sec > SLOW_SCENE_S:
                out.append(f"pacing: scene {i} runs ~{sec:.0f}s; split it or add a reveal/new person/camera move")
            bg = place(sc)
            cam = sc.get("cam", (1.0, 1.04, 0.5, 0.5))
            # same place but clearly reframed (zoom or focus point moved) still counts as a new picture
            same = last is not None and bg == last[0] and all(abs(x - y) < 0.15 for x, y in zip(cam[1:], last[1][1:]))
            run = run + 1 if same else 1
            last = (bg, cam)
            if run == 3:
                out.append(f"pacing: scenes {i - 2}-{i} all in '{bg}'; change place, time of day or framing")
        else:
            run, last = 0, None
    total = est_story(st)
    choices = sum(sc["kind"] == "choice" for sc in scenes)
    if total > 300 and choices < 2:
        out.append(f"pacing: ~{total / 60:.1f} min with {choices} choice screen(s); long stories need one per big turn")
    if total > MAX_STORY_S:
        out.append(f"pacing: ~{total / 60:.1f} min is over the ~10 min ceiling")
    return out


def craft(st):
    """Script problems that make a story weaker (dialogue-first series rules). Returns a list of warnings."""
    out, scenes, width = [], st["scenes"], _width()
    story = [s for s in scenes if s["kind"] == "story"]
    first = next((s for s in scenes if s.get("lines")), None)
    if not first or not first["lines"][0][1]:
        out.append("hook: the first spoken line is the narrator; open on a character, mid-moment")
    for i, s in enumerate(scenes, 1):
        for l in s.get("lines", []):
            if s["kind"] == "story" and not l[1] and s is not story[-1]:
                out.append(f"scene {i}: narrator inside the story; show it with dialogue or a chip instead")
            if s["kind"] == "story" and len(l[3]) > MAX_CHUNKS:
                out.append(f"scene {i}: {l[1] or 'Narrator'} speaks {len(l[3])} chunks; split it or cut it")
            pre = (l[1] + ": ") if l[1] else ""
            for c in l[3]:
                if any(width(pre + p) > LINE_PX for p in split_caption(pre, c, width)):
                    out.append(f"scene {i}: caption still wraps after auto-split (one very long word?): {c!r}")
    if not any(s["kind"] == "choice" for s in scenes):
        out.append("no choice screen: viewers need a moment to decide")
    if not any(s["kind"] == "steps" for s in scenes):
        out.append("no lesson card")
    return out + pacing(st)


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
    ap.add_argument("--check", action="store_true", help="script-craft warnings for the slug, or every story")
    ap.add_argument("--allow-similar", action="store_true", help="owner agreed to a deliberate sequel")
    ap.add_argument("--queue", metavar="YYYY-MM-DD", help="add to longform_manifest.json at 21:00 IST on this date")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # titles carry emoji; Windows consoles default to cp1252
    import stories
    if a.topics:
        topics(stories.STORIES)
        return
    if a.check:
        n = 0
        for st in stories.STORIES:
            if a.slug and st["slug"] != a.slug:
                continue
            if a.slug:
                print(f'{st["slug"]}: ~{est_story(st) / 60:.1f} min, {len(st["scenes"])} scenes')
            for w in craft(st):
                print(f'{st["slug"]}: {w}')
                n += 1
        print(f"{n} warning(s)")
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
    for w in craft(st):
        print("craft:", w)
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
