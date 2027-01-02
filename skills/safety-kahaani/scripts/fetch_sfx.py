"""Fill empty sfx/<kind>/ folders with real recorded sounds from Wikimedia Commons or Freesound (CC0 / free licences).

    python fetch_sfx.py                      # download for every kind that has no files yet (Commons -> Freesound CC0)
    python fetch_sfx.py --dry-run            # only list what it would take
    python fetch_sfx.py --source freesound   # search Freesound CC0 1.0 directly (faster when Commons search is busy)
    python fetch_sfx.py --kind horn --kind siren --per-kind 2

Rules it follows:
- licences: Public domain, CC0, CC BY, CC BY-SA only (Freesound fallback requires CC0 1.0 confirmed on the sound page);
  every file is written to sfx/CREDITS.md (author, licence, source) so attribution travels with the files.
- the file title must name the sound (KINDS[kind]["must"]) so music tracks are not picked up; max 4 MB.
- the bytes must really be audio (Ogg / WAV / MP3 / FLAC header) and, when ffprobe is on PATH, last a sensible time:
  one-shots <= 30 s, beds >= 6 s. Rejected downloads are deleted.
Listen to new files before a render goes out: a wrong sound is worse than none (sfx.py plays nothing for an empty kind).
Standard library only.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SFX = os.path.join(os.getcwd(), "sfx") if os.path.isdir(os.path.join(os.getcwd(), "sfx")) else os.path.join(HERE, "sfx")
API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "sfx-fetch/1.0 (personal script; standard library urllib)"}
OK_LICENCES = ("public domain", "cc0", "cc by ", "cc by-sa", "cc-by", "pd")
MAX_BYTES = 4_000_000
PAUSE = 3  # seconds between API calls; Commons asks clients to go slowly

# kind -> search phrases and words one of which must be in the file title; "bed" = a loop under speech
KINDS = {
    "horn": dict(q=["car horn", "truck horn", "vehicle horn honk"], must=["horn", "honk"]),
    "brakes": dict(q=["car brakes screech", "tyre screech", "tire squeak skid"], must=["brake", "screech", "skid", "squeal", "squeak", "tire", "tyre"]),
    "crash": dict(q=["car crash", "car collision impact"], must=["crash", "collision", "impact"], avoid=["plane", "cymbal", "drum"]),
    "siren": dict(q=["ambulance siren", "police siren", "fire engine siren"], must=["siren"]),
    "glass": dict(q=["glass breaking", "glass shatter"], must=["glass", "shatter"]),
    "splash": dict(q=["water splash", "splash sound"], must=["splash"]),
    "cough": dict(q=["cough sound", "man coughing"], must=["cough"]),
    "dog_bark": dict(q=["dog bark", "puppy bark growl"], must=["bark", "dog", "puppy", "growl"]),
    "phone_ring": dict(q=["telephone ringing", "phone ring"], must=["ring", "phone", "telephone"]),
    "door_open": dict(q=["door opening", "door creak"], must=["door"], avoid=["knock", "knocking"]),
    "lift_ding": dict(q=["elevator ding", "lift bell ding"], must=["ding", "chime", "bell", "elevator"], avoid=["truck", "forklift", "hydraulic", "music"],
                      maxlen=10),
    "alarm_bell": dict(q=["alarm bell", "fire alarm bell"], must=["alarm", "bell"]),
    "traffic": dict(q=["highway traffic ambience", "car passing traffic"], must=["traffic", "street", "road", "highway", "car"], bed=True,
                    avoid=["announcement", "please", "streetcar", "crash", "horn"]),
    "crowd": dict(q=["crowd ambience", "market crowd noise", "fair crowd"], must=["crowd", "market", "people", "bazaar"], bed=True),
    "fire": dict(q=["fire crackling", "burning fire sound"], must=["fire", "crackl", "burning", "flame"], bed=True),
    "night": dict(q=["night crickets", "crickets chirping night"], must=["cricket", "night"], bed=True),
    "river": dict(q=["river flowing water", "stream water sound"], must=["river", "stream", "water", "brook"], bed=True),
    "wind": dict(q=["wind blowing sound", "wind howling"], must=["wind"], bed=True),
    "office": dict(q=["office ambience", "keyboard typing office"], must=["office", "typing", "keyboard"], bed=True),
    "hospital": dict(q=["hospital ambience", "heart monitor beep"], must=["hospital", "monitor", "beep", "ecg"], bed=True),
    "lift_hum": dict(q=["elevator hum", "elevator ambience", "machine hum"], must=["hum", "elevator", "lift", "ventilation", "ac"], bed=True, avoid=["truck", "shredder", "ding"]),
}
MAGIC = (b"OggS", b"RIFF", b"ID3", b"fLaC", b"\xff\xfb", b"\xff\xf3", b"\xff\xf2")
FS_UA = {"User-Agent": "Mozilla/5.0 (compatible; sfx-fetch/1.0)"}


def freesound_candidates(kind):
    """Search Freesound for CC0 1.0 recordings and verify CC0 + HQ preview URL on each sound's own page."""
    spec, seen, out = KINDS[kind], set(), []
    links = []
    for q in spec["q"]:
        url = "https://freesound.org/search/?" + urllib.parse.urlencode({"q": q, "f": 'license:"Creative Commons 0"'})
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=FS_UA), timeout=25) as r:
                html = r.read(1_500_000).decode("utf-8", "replace")
        except OSError:
            continue
        for p in re.findall(r"/people/[A-Za-z0-9_.\-]+/sounds/\d+/", html):
            if p not in seen:
                seen.add(p)
                links.append(p)
        time.sleep(1)
    for p in links[:12]:
        page = "https://freesound.org" + p
        try:
            with urllib.request.urlopen(urllib.request.Request(page, headers=FS_UA), timeout=25) as r:
                html = r.read(1_500_000).decode("utf-8", "replace")
        except OSError:
            continue
        if not re.search(r"creativecommons\.org/publicdomain/zero/1\.0|Creative Commons 0", html):
            continue
        m_prev = re.search(r'https://cdn\.freesound\.org/previews/\d+/\d+_\d+-hq\.(?:mp3|ogg)', html)
        if not m_prev or urllib.parse.urlparse(m_prev.group(0)).hostname != "cdn.freesound.org":
            continue
        m_title = re.search(r"<title>(.*?)</title>", html, re.S)
        raw_t = re.sub(r"\s+", " ", m_title.group(1)).strip() if m_title else p
        raw_t = re.sub(r"^Freesound\s*-\s*", "", raw_t)
        m_auth = re.search(r"^/people/([A-Za-z0-9_.\-]+)/sounds/", p)
        artist = m_auth.group(1) if m_auth else "unknown"
        title = re.sub(r"\s+by\s+" + re.escape(artist) + r"\s*$", "", raw_t, flags=re.I)
        low = title.lower()
        words = re.findall(r"[a-z]+", low)
        if not any(w.startswith(m) for w in words for m in spec["must"]):
            continue
        if any(w.startswith(a) for w in words for a in spec.get("avoid", []) + ["laugh", "announcement"] if a not in spec["must"]):
            continue
        if re.search(r"song|music|remix|beat|synth|voice|speech", low):
            continue
        out.append(dict(title="File:" + title, url=m_prev.group(0), page=page, size=0, licence="CC0 1.0", artist=artist,
                        convert_ogg=True))
        time.sleep(0.5)
        if len(out) >= 6:
            break
    return out


class Busy(OSError):
    """Commons kept refusing (rate limit or 'search too busy') after all retries."""


def api(params, tries=5):
    """One Commons API call, spaced out (PAUSE seconds) and retried with growing waits on HTTP 429 / 'too busy'."""
    url = API + "?" + urllib.parse.urlencode({**params, "format": "json"})
    wait = 10
    for _ in range(tries):
        time.sleep(PAUSE)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                d = json.load(r)
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
            d = {"error": {"code": "http-429", "info": "too many requests"}}
        err = d.get("error")
        if not err:
            return d
        if "busy" not in err.get("code", "") and err.get("code") != "http-429":
            raise OSError(f"Commons API error {err.get('code')}: {err.get('info')}")
        time.sleep(wait)
        wait *= 2
    raise Busy("Commons is rate-limiting or too busy; run again later")


def plain(html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html or "")).strip()[:120]


# used when Commons search is busy: sound-effect categories (and one level of their sub-categories), no search needed
CATEGORIES = ["Audio files of sound effects", "Sound effects", "Sirens", "Coughing", "Alarm bells"]
AUDIO_EXT = (".ogg", ".oga", ".wav", ".mp3", ".flac")
_pool = None


def category_pool():
    """Every audio file in CATEGORIES (+ direct sub-categories), with imageinfo, fetched once per run."""
    global _pool
    if _pool is not None:
        return _pool
    cats, titles = list(CATEGORIES), []
    for c in list(cats):
        d = api({"action": "query", "list": "categorymembers", "cmtitle": "Category:" + c, "cmtype": "subcat", "cmlimit": "50"})
        cats += [m["title"][9:] for m in d.get("query", {}).get("categorymembers", [])]
    for c in cats:
        d = api({"action": "query", "list": "categorymembers", "cmtitle": "Category:" + c, "cmtype": "file", "cmlimit": "500"})
        titles += [m["title"] for m in d.get("query", {}).get("categorymembers", []) if m["title"].lower().endswith(AUDIO_EXT)]
    pages = {}
    titles = sorted(set(titles))
    for i in range(0, len(titles), 50):
        d = api({"action": "query", "titles": "|".join(titles[i:i + 50]), "prop": "imageinfo",
                 "iiprop": "url|size|extmetadata", "iiextmetadatafilter": "LicenseShortName|Artist"})
        pages.update({p["title"]: p for p in d.get("query", {}).get("pages", {}).values() if "imageinfo" in p})
    _pool = list(pages.values())
    print(f"(search busy: using {len(_pool)} audio files from {len(cats)} sound categories)")
    return _pool


def pages_for(kind):
    """Commons pages that may suit a kind: full-text search, or the category pool when search is busy."""
    try:
        out = []
        for q in KINDS[kind]["q"]:
            d = api({"action": "query", "generator": "search", "gsrnamespace": "6", "gsrsearch": f"{q} filetype:audio",
                     "gsrlimit": "20", "prop": "imageinfo", "iiprop": "url|size|extmetadata",
                     "iiextmetadatafilter": "LicenseShortName|Artist"}, tries=2)
            out += list(d.get("query", {}).get("pages", {}).values())
        return out
    except Busy:
        return category_pool()


def candidates(kind):
    spec, seen, out = KINDS[kind], set(), []
    for p in pages_for(kind):
        t = p["title"]
        if t in seen or "imageinfo" not in p:
            continue
        seen.add(t)
        ii = p["imageinfo"][0]
        lic = ii.get("extmetadata", {}).get("LicenseShortName", {}).get("value", "")
        low = t.lower()
        words = re.findall(r"[a-z]+", low)
        # whole-word match (stem-style: "cough" matches "coughing", but "bell" no longer matches "Campbell")
        if not any(w.startswith(m) for w in words for m in spec["must"]):
            continue
        if any(w.startswith(a) for w in words for a in spec.get("avoid", []) + ["laugh", "announcement"] if a not in spec["must"]):
            continue
        if re.search(r"isrc|kevin macleod|song|music|remix", low):
            continue
        if not lic or not any(lic.lower().startswith(a) or a in lic.lower() for a in OK_LICENCES):
            continue
        if ii.get("size", 0) > MAX_BYTES:
            continue
        out.append(dict(title=t, url=ii["url"], page=ii.get("descriptionurl", ""), size=ii.get("size", 0), licence=lic,
                        artist=plain(ii.get("extmetadata", {}).get("Artist", {}).get("value", ""))))
    free = ("public domain", "cc0", "pd")  # no credit needed: take these first
    return sorted(out, key=lambda c: (not any(c["licence"].lower().startswith(f) for f in free), c["size"]))


def duration(path):
    if not shutil.which("ffprobe"):
        return None
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                       capture_output=True, text=True, timeout=60)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return None


def fetch(c, kind):
    ext = os.path.splitext(urllib.parse.urlparse(c["url"]).path)[1].lower()
    ext = ".ogg" if ext in (".oga", ".ogv") else ext
    if ext not in (".ogg", ".wav", ".mp3", ".flac"):
        return None, "format " + ext
    stem = re.sub(r"[^A-Za-z0-9]+", "_", os.path.splitext(c["title"][5:])[0]).strip("_")[:55]
    if c.get("artist") and c.get("convert_ogg"):
        stem = (stem + "_" + re.sub(r"[^A-Za-z0-9]+", "", c["artist"])[:14])[:60]
    folder = os.path.join(SFX, kind)
    os.makedirs(folder, exist_ok=True)
    raw_path = os.path.join(folder, stem + ext)
    hdr = FS_UA if c.get("convert_ogg") else UA
    limit = 8_000_000 if c.get("convert_ogg") else MAX_BYTES
    with urllib.request.urlopen(urllib.request.Request(c["url"], headers=hdr), timeout=20) as r:
        cl = int(r.headers.get("Content-Length") or 0)
        if cl > limit:
            return None, f"too big ({cl // 1024} KB)"
        data = r.read(limit + 1)
    if len(data) > limit or not data.startswith(MAGIC):
        return None, "not an audio file or too big"
    with open(raw_path, "wb") as f:
        f.write(data)
    path = raw_path
    bed = KINDS[kind].get("bed")
    if c.get("convert_ogg") and shutil.which("ffmpeg"):
        dur0 = duration(raw_path)
        if dur0 is not None and ((bed and dur0 < 6) or (not bed and dur0 > 60)):
            os.remove(raw_path)
            return None, f"raw length {dur0:.1f}s does not suit a {'bed' if bed else 'one-shot'}"
        ogg_path = os.path.join(folder, stem + ".ogg")
        trim = 30 if bed else KINDS[kind].get("maxlen", 10)
        af = f"silenceremove=start_periods=1:start_threshold=-50dB,atrim=0:{trim}"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw_path, "-af", af, "-ac", "1", "-ar", "44100",
                        "-c:a", "libvorbis", "-q:a", "5", ogg_path], check=True)
        if raw_path != ogg_path and os.path.exists(raw_path):
            os.remove(raw_path)
        path = ogg_path
    dur = duration(path)
    if dur is not None and ((bed and dur < 6) or (not bed and (dur < 0.25 or dur > KINDS[kind].get("maxlen", 30)))):
        os.remove(path)
        return None, f"length {dur:.1f}s does not suit a {'bed' if bed else 'one-shot'}"
    return path, f"{dur:.1f}s" if dur else "ok"


def credit(kind, c, path):
    p = os.path.join(SFX, "CREDITS.md")
    new = not os.path.exists(p)
    with open(p, "a", encoding="utf-8") as f:
        if new:
            f.write("# Sound credits\n\nFiles fetched by fetch_sfx.py from Wikimedia Commons. Keep this file with the sounds;\n"
                    "CC BY / CC BY-SA files need this credit (also add it to the video description when used).\n\n"
                    "| kind | file | author | licence | source |\n|---|---|---|---|---|\n")
        f.write(f"| {kind} | {os.path.basename(path)} | {c['artist'] or 'unknown'} | {c['licence']} | {c['page']} |\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--kind", action="append", help="only these kinds (default: every empty kind)")
    ap.add_argument("--per-kind", type=int, default=2)
    ap.add_argument("--source", choices=("auto", "commons", "freesound"), default="auto")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    import sfx  # a kind already covered (own folder or the CC0 files bundled in the skills repo) is left alone
    kinds = a.kind or [k for k in KINDS if not sfx.files_for(k)]
    for kind in kinds:
        if kind not in KINDS:
            print(f"{kind}: unknown kind, skipped")
            continue
        try:
            cs = []
            if a.source in ("auto", "commons"):
                cs = candidates(kind)
            if not cs and a.source in ("auto", "freesound"):
                cs = freesound_candidates(kind)
        except OSError as e:
            print(f"{kind}: search failed ({e})")
            continue
        got = 0
        for c in cs:
            if got >= a.per_kind:
                break
            if a.dry_run:
                print(f"{kind}: would take {c['title']} ({c['size'] // 1024} KB, {c['licence']})")
                got += 1
                continue
            try:
                path, note = fetch(c, kind)
            except OSError as e:
                path, note = None, str(e)
            if path:
                credit(kind, c, path)
                got += 1
                print(f"{kind}: + {os.path.basename(path)} ({note}, {c['licence']})")
            else:
                print(f"{kind}: skipped {c['title'][:60]} ({note})")
        if not got:
            print(f"{kind}: nothing suitable found; add a file by hand (see sfx/NEEDED.md)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
