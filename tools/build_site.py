"""Build the showcase site and the skill downloads.

    python -I -X utf8 tools/build_site.py                # -> _site/ (static, ready for GitHub Pages)
    python -I -X utf8 tools/build_site.py --out dist     # another output folder
    python -I -m http.server 8000 --directory _site      # preview it locally

For every skills/<name>/SKILL.md this writes:
  _site/downloads/<name>.zip           the installable skill (top folder <name>/), same rules as the skill's package.ps1
  _site/downloads/manifest.json        name, size, sha256, file count and build time of every zip (the page reads it)
  _site/data/<name>.catalog.json      the skill's menu of names (when it has scripts/catalog.py)
For every projects/<name>/tracker.json (see projects/README.md):
  _site/data/projects/<name>.json      the production tracker the tracker.html dashboard draws
  _site/data/projects/index.json       the list of projects
and copies site/ (the pages) plus the fonts the pages borrow from the skills (single source, nothing duplicated in git).
Standard library only.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import zipfile

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SKILLS = os.path.join(ROOT, "skills")
SITE = os.path.join(ROOT, "site")
PROJECTS = os.path.join(ROOT, "projects")

# what never ships in a skill zip (mirrors skills/rangmanch/scripts/package.ps1)
SKIP_DIRS = {".venv", "venv", "__pycache__", "node_modules", ".git", "out", "renders", "cache", ".cache", "_tests", "tmp"}
SKIP_EXT = {".mp4", ".mov", ".mkv", ".webm", ".log", ".pyc", ".zip", ".m4a", ".aac"}
MUSIC_EXT = {".mp3", ".wav", ".flac"}
SKIP_NAMES = {"Thumbs.db", ".DS_Store", "desktop.ini"}
# pages borrow these fonts from the skill (OFL 1.1; licence texts are copied with them)
SITE_FONTS = {
    "rangmanch": ["engine/fonts/Cinzel-Black.ttf", "engine/fonts/YatraOne-Regular.ttf",
                  "engine/fonts/OFL-Cinzel.txt", "engine/fonts/OFL-YatraOne.txt"],
}
FIXED_TIME = (2026, 1, 1, 0, 0, 0)  # every zip entry gets this time, so an unchanged skill gives the same bytes


def frontmatter(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    if not m:
        raise SystemExit(f"{path}: no YAML front matter")
    block = m.group(1)
    name = re.search(r"^name:\s*(\S+)", block, re.M)
    if not name:
        raise SystemExit(f"{path}: front matter has no name")
    desc = re.search(r"^description:\s*>?-?\s*\n((?:[ \t]+.*\n?)+)", block, re.M)
    description = " ".join(line.strip() for line in desc.group(1).splitlines()) if desc else ""
    return name.group(1), description


def wanted(rel_dir, fn):
    ext = os.path.splitext(fn)[1].lower()
    low = fn.lower()
    if fn in SKIP_NAMES or ext in SKIP_EXT or fn.upper().startswith("READY"):
        return False
    if ext in MUSIC_EXT and not rel_dir.startswith(("assets/sfx", "assets/indian")):
        return False  # music never ships; only the CC0 effects and instruments do
    if "mixkit" in low or "not_shippable" in low or "local_only" in low:
        return False
    return True


def pack(skill_dir, name, out_zip):
    n = 0
    with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for dp, dns, fns in os.walk(skill_dir):
            dns[:] = sorted(d for d in dns if d not in SKIP_DIRS)
            rel_dir = os.path.relpath(dp, skill_dir).replace("\\", "/")
            for fn in sorted(fns):
                if not wanted(rel_dir, fn):
                    continue
                arc = f"{name}/{fn}" if rel_dir == "." else f"{name}/{rel_dir}/{fn}"
                info = zipfile.ZipInfo(arc, FIXED_TIME)
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                with open(os.path.join(dp, fn), "rb") as src:
                    z.writestr(info, src.read())
                n += 1
    return n


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def publish_projects(out):
    """Copy every projects/<name>/tracker.json for the dashboard; each must be valid JSON with a known schema."""
    pdir = os.path.join(out, "data", "projects")
    os.makedirs(pdir, exist_ok=True)
    index = []
    for name in sorted(os.listdir(PROJECTS)) if os.path.isdir(PROJECTS) else []:
        src = os.path.join(PROJECTS, name, "tracker.json")
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", name) or not os.path.isfile(src):
            continue
        with open(src, encoding="utf-8") as f:
            data = json.load(f)
        if not str(data.get("schema", "")).startswith("keshav-tracker/"):
            raise SystemExit(f"{src}: missing schema 'keshav-tracker/1' (see projects/README.md)")
        with open(os.path.join(pdir, f"{name}.json"), "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False)
        index.append({"id": name, "name": (data.get("project") or {}).get("name", name), "updated": data.get("updated", "")})
        print(f"project {name}: tracker -> data/projects/{name}.json")
    channels = []
    reg = os.path.join(PROJECTS, "channels.json")
    if os.path.isfile(reg):
        with open(reg, encoding="utf-8") as f:
            channels = json.load(f).get("channels", [])
        known = {p["id"] for p in index}
        for c in channels:
            for s in c.get("slots", []):
                if s.get("project") and s["project"] not in known:
                    raise SystemExit(f"projects/channels.json: {c.get('name')} {s.get('time')} names unknown project {s['project']!r}")
    with open(os.path.join(pdir, "index.json"), "w", encoding="utf-8") as f:
        json.dump({"projects": index, "channels": channels}, f, ensure_ascii=False, indent=1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=os.path.join(ROOT, "_site"))
    a = ap.parse_args()
    out = os.path.abspath(a.out)
    if out in (ROOT, SKILLS, SITE):
        raise SystemExit("refusing to build into the repo root, skills/ or site/")
    if os.path.isdir(out):
        shutil.rmtree(out)
    shutil.copytree(SITE, out)
    dl = os.path.join(out, "downloads")
    os.makedirs(dl, exist_ok=True)

    built = []
    for name_dir in sorted(os.listdir(SKILLS)):
        skill_dir = os.path.join(SKILLS, name_dir)
        md = os.path.join(skill_dir, "SKILL.md")
        if not os.path.isfile(md):
            continue
        name, description = frontmatter(md)
        zpath = os.path.join(dl, f"{name}.zip")
        files = pack(skill_dir, name, zpath)
        with zipfile.ZipFile(zpath) as z:
            bad = z.testzip()
        if bad:
            raise SystemExit(f"{zpath}: corrupt entry {bad}")
        built.append({"name": name, "zip": f"downloads/{name}.zip", "bytes": os.path.getsize(zpath),
                      "sha256": sha256(zpath), "files": files, "description": description})
        # a skill with scripts/catalog.py publishes its menu of names for the page's explorer
        cat = os.path.join(skill_dir, "scripts", "catalog.py")
        if os.path.isfile(cat):
            res = subprocess.run([sys.executable, "-I", "-X", "utf8", cat, "--json"], capture_output=True, text=True,
                                 encoding="utf-8", check=False)
            if res.returncode != 0:
                raise SystemExit(f"{cat} failed (exit {res.returncode}): {res.stderr.strip()[:400]}")
            json.loads(res.stdout)  # must be valid JSON before it is published
            os.makedirs(os.path.join(out, "data"), exist_ok=True)
            with open(os.path.join(out, "data", f"{name}.catalog.json"), "w", encoding="utf-8") as f:
                f.write(res.stdout)
        for rel in SITE_FONTS.get(name, []):
            dst = os.path.join(out, "assets", "fonts", os.path.basename(rel))
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(os.path.join(skill_dir, rel), dst)
        print(f"{name}: {files} files -> {zpath} ({os.path.getsize(zpath) / 1e6:.1f} MB)")

    if not built:
        raise SystemExit("no skills found under skills/")
    manifest = {"built": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "skills": built}
    with open(os.path.join(dl, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
    publish_projects(out)
    open(os.path.join(out, ".nojekyll"), "w").close()
    print(f"site -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
