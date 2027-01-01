"""Sound for world-studio videos: pick real recordings per kind and mix a cue list into one track mastered to -14 LUFS.

Every sound is a real recording from assets/sfx/<kind>/ (fetched by fetch_sfx.py, credited in assets/sfx/CREDITS.md).
Nothing is synthesised. A kind with no files is skipped silently, so a missing sound never breaks a render; the render
prints which kinds were missing so they can be fetched before the video goes out.
"""
import os
import random
import shutil
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
SFX = os.path.join(os.path.dirname(HERE), "assets", "sfx")
EXT = (".ogg", ".wav", ".mp3", ".flac", ".oga")


def files_for(kind):
    d = os.path.join(SFX, kind)
    if not os.path.isdir(d):
        return []
    return sorted(os.path.join(d, f) for f in os.listdir(d) if f.lower().endswith(EXT))


def pick(kind, rng):
    fs = files_for(kind)
    return rng.choice(fs) if fs else None


def duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                       capture_output=True, text=True, timeout=60)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


def credits_for(paths):
    """CREDITS.md rows for the files used (for the video description)."""
    p = os.path.join(SFX, "CREDITS.md")
    if not os.path.exists(p):
        return []
    names = {os.path.basename(x) for x in paths}
    rows = []
    with open(p, encoding="utf-8") as f:
        for line in f:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 5 and cells[1] in names:
                rows.append(dict(kind=cells[0], file=cells[1], author=cells[2], licence=cells[3], source=cells[4]))
    return rows


def mix(cues, beds, total, out_path, seed=0):
    """cues: [(kind, t_seconds, gain_db[, max_seconds])] one-shots. beds: [(kind, start, end, gain_db)] looped under a span.
    Writes a stereo 48 kHz AAC-ready WAV at -14 LUFS. Returns (files_used, kinds_missing)."""
    rng = random.Random(seed)
    inputs, filters, labels, used, missing = [], [], [], [], set()
    n_in = 0
    for kind, start, end, gain in beds:
        long_enough = [x for x in files_for(kind) if duration(x) >= end - start]   # avoid an audible loop seam
        f = rng.choice(long_enough) if long_enough else pick(kind, rng)
        if not f:
            missing.add(kind)
            continue
        i, n_in = n_in, n_in + 1
        inputs += ["-stream_loop", "-1", "-i", f]
        span = max(0.1, end - start)
        fade = min(1.5, span / 4)
        filters.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{span:.3f},"
                       f"afade=t=in:d={fade:.2f},afade=t=out:st={span - fade:.3f}:d={fade:.2f},volume={gain}dB,"
                       f"adelay={int(start * 1000)}:all=1[b{i}]")
        labels.append(f"[b{i}]")
        used.append(f)
    for cue in cues:
        kind, t, gain = cue[:3]
        cut = f",atrim=0:{cue[3]},afade=t=out:st={max(0, cue[3] - 0.08)}:d=0.08" if len(cue) > 3 else ""
        f = pick(kind, rng)
        if not f:
            missing.add(kind)
            continue
        i, n_in = n_in, n_in + 1
        inputs += ["-i", f]
        filters.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo{cut},volume={gain}dB,"
                       f"adelay={int(max(0, t) * 1000)}:all=1[c{i}]")
        labels.append(f"[c{i}]")
        used.append(f)
    if not labels:  # silent track so the video still has audio
        cmd = ["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo", "-t", f"{total:.3f}", out_path]
        subprocess.run(cmd, check=True)
        return used, sorted(missing)
    fc = ";".join(filters) + ";" + "".join(labels) + f"amix=inputs={len(labels)}:normalize=0:dropout_transition=0," \
        f"atrim=0:{total:.3f},apad=whole_dur={total:.3f}[out]"
    raw = out_path + ".raw.wav"
    cmd = ["ffmpeg", "-y", "-v", "error"] + inputs + ["-filter_complex", fc, "-map", "[out]", "-ac", "2", "-ar", "48000", raw]
    subprocess.run(cmd, check=True)
    master(raw, out_path)
    os.remove(raw)
    return sorted(set(used)), sorted(missing)


def master(src, dst, target=-14.0):
    """Two-pass loudnorm: measure, then normalise linearly to `target` LUFS with a -1.5 dBTP ceiling."""
    import json
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af", f"loudnorm=I={target}:TP=-1.5:LRA=11:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True)
    m = json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
    af = (f"loudnorm=I={target}:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,"
          "aresample=192000,alimiter=limit=0.66:level=false:attack=1:release=60,aresample=48000")
    # linear loudnorm has no limiter of its own; short hits (splat, thud) overshoot, so cap peaks near -3.6 dBFS (AAC adds ~2 dB overshoot)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-af", af, "-ar", "48000", dst], check=True)


def true_peak(path):
    """True peak (dBTP) of a file's audio, measured by ffmpeg's ebur128."""
    import re
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = re.findall(r"Peak:\s+(-?[\d.]+|-inf) dBFS", r.stderr)
    return float(m[-1]) if m and m[-1] != "-inf" else -99.0


def mux(video, wav, dst, ceiling=-1.0):
    """Mux video + mastered wav to AAC, then check the encoded true peak; AAC adds overshoot the limiter cannot see,
    so if the result is above `ceiling` dBTP, turn the audio down by the excess and encode again."""
    gain = 0.0
    vd = duration(video)
    for _ in range(3):
        # short fades at both ends: a hard cut where -shortest trims the audio made a click that read as +2 dBTP
        af = ["-af", f"afade=t=in:d=0.03,afade=t=out:st={max(0.0, vd - 0.12):.3f}:d=0.12,volume={gain:.2f}dB"]
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", video, "-i", wav, "-c:v", "copy", *af, "-c:a", "aac",
                        "-b:a", "192k", "-shortest", "-movflags", "+faststart", dst], check=True)
        tp = true_peak(dst)
        if tp <= ceiling:
            return tp
        gain += ceiling - tp - 0.3
    return tp


def have_ffmpeg():
    return bool(shutil.which("ffmpeg") and shutil.which("ffprobe"))
