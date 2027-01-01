"""Extract 24-fps RMS audio envelope + clean deduplicated Hindi transcript from VTT for one or more episode directories."""
import json
import math
import os
import re
import struct
import subprocess
import sys


def parse_ts(s):
    h, m, rest = s.split(":")
    return int(h) * 3600 + int(m) * 60 + float(rest)


def clean_vtt(vtt_path):
    txt = open(vtt_path, encoding="utf-8").read()
    blocks = re.split(r"\r?\n\r?\n", txt)
    cues = []
    for b in blocks:
        lines = [l.strip() for l in b.splitlines() if l.strip()]
        ts_idx = next((i for i, l in enumerate(lines) if "-->" in l), -1)
        if ts_idx < 0:
            continue
        m = re.match(r"(\d+:\d+:\d+\.\d+)\s+-->\s+(\d+:\d+:\d+\.\d+)", lines[ts_idx])
        if not m:
            continue
        t0, t1 = parse_ts(m.group(1)), parse_ts(m.group(2))
        if t1 - t0 < 0.08:
            continue
        body = " ".join(lines[ts_idx + 1:])
        body = re.sub(r"<[^>]+>", "", body)
        body = re.sub(r"\s+", " ", body).strip()
        if not body:
            continue
        if cues and body == cues[-1]["text"]:
            cues[-1]["end"] = max(cues[-1]["end"], t1)
            continue
        if cues and body.startswith(cues[-1]["text"]) and len(body) > len(cues[-1]["text"]):
            cues[-1]["text"] = body
            cues[-1]["end"] = max(cues[-1]["end"], t1)
            continue
        cues.append({"start": round(t0, 2), "end": round(t1, 2), "text": body})
    return cues


def prep_episode(ep_dir):
    src = os.path.join(ep_dir, "source")
    aud_dir = os.path.join(ep_dir, "audio")
    sb_dir = os.path.join(ep_dir, "storyboard")
    for d in (aud_dir, sb_dir, os.path.join(ep_dir, "render"), os.path.join(ep_dir, "verify"), os.path.join(ep_dir, "youtube_pack")):
        os.makedirs(d, exist_ok=True)

    m4a = os.path.join(src, "original_audio.m4a")
    if not os.path.exists(m4a):
        cands = [f for f in os.listdir(src) if f.startswith("original_audio.")]
        if not cands:
            raise FileNotFoundError(f"No original_audio.* found in {src}")
        m4a = os.path.join(src, cands[0])

    dur = float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=nw=1:nk=1", m4a,
    ]).decode().strip())

    pcm = subprocess.check_output([
        "ffmpeg", "-y", "-loglevel", "error", "-i", m4a,
        "-ac", "1", "-ar", "16000", "-f", "s16le", "-",
    ])
    samples = struct.unpack(f"<{len(pcm)//2}h", pcm)
    fps = 24
    hop = int(round(16000 / fps))
    n_frames = int(math.ceil(dur * fps))
    raw_rms = []
    for i in range(n_frames):
        seg = samples[i * hop : (i + 1) * hop]
        raw_rms.append(math.sqrt(sum(x * x for x in seg) / len(seg)) / 32768.0 if seg else 0.0)
    peak = max(raw_rms) or 1.0
    norm = [round(min(1.0, v / (peak * 0.72)), 4) for v in raw_rms]
    sm = [round(sum(norm[max(0, i - 1):min(len(norm), i + 2)]) / len(norm[max(0, i - 1):min(len(norm), i + 2)]), 4) for i in range(len(norm))]
    json.dump({"fps": fps, "duration": round(dur, 3), "frames": sm}, open(os.path.join(aud_dir, "audio_env.json"), "w", encoding="utf-8"))

    vtt = os.path.join(src, "subs.hi-orig.vtt")
    if not os.path.exists(vtt):
        vtt = os.path.join(src, "subs.hi.vtt")
    cues = clean_vtt(vtt) if os.path.exists(vtt) else []
    json.dump(cues, open(os.path.join(sb_dir, "raw_vtt_cues.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"=== {os.path.basename(ep_dir)} ({dur:.2f}s, {len(sm)} RMS frames, {len(cues)} cues) ===")
    for c in cues:
        print(f"  [{c['start']:6.2f} -> {c['end']:6.2f}] {c['text']}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python prep_episode_audio.py <ep_dir> [<ep_dir2> ...]")
        sys.exit(1)
    for d in sys.argv[1:]:
        prep_episode(d)
