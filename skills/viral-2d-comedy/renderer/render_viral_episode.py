"""
Generic Data-Driven Viral Squad Smooth-2.5D Episode Renderer (₹0 API Cost!)
Reads an episode_plan.json and builds:
  1. Crisp Chrome Canvas Nirmala UI top banner, speaker-badged captions, & comic stickers
  2. High-CTR 1280x720 Viral Squad 2.5D 16:9 YouTube Thumbnail (DoF background + character relief)
  3. Full 1080x1920 24fps HD Master MP4 + <50 MiB UploadReady MP4 (4 parallel Chrome workers + HTTP/1.1 keep-alive)
     with 2.5D multi-plane parallax, pre-cached background DoF blur, grounded radial contact + cast shadows,
     speaker foreground depth focus & Z-ordering, RMS squash-and-stretch + walk bob, and scene-aware lighting
  4. 4x4 16-frame Visual QA contact sheet
  5. Ready-to-upload schedule_meta.json for backend/AnimStudio.YouTubeCli

Usage:
  python render_viral_episode.py <path/to/episode_plan.json>
"""
import base64
import http.server
import json
import math
import os
import shutil
import socketserver
import subprocess
import sys
import tempfile
import threading
import time
import urllib.parse
from io import BytesIO
from PIL import Image, ImageDraw

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# Versioned copy of the AnimStudio factory renderer (skills/viral-2d-comedy/renderer). The toon engine itself stays in
# Keshav-AnimStudio-AI/frontend; paths come from scripts/paths.py (side-by-side checkout, env vars or comedy.local.json).
sys.path.insert(0, os.path.join(os.path.dirname(SCRIPT_DIR), "scripts"))
import paths as _paths  # noqa: E402
REPO_ROOT = _paths.ANIMSTUDIO
PACK_ROOT = _paths.PACK
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
ESBUILD = os.path.join(REPO_ROOT, "frontend", "node_modules", ".bin", "esbuild.cmd")
_BUILD = os.path.join(tempfile.gettempdir(), "comedy_renderer")
BUNDLE_ENTRY = os.path.join(_BUILD, "bundle_toon_entry.ts")
BUNDLE_JS = os.path.join(_BUILD, "_toon_engine_bundle.js")
_FE = os.path.join(REPO_ROOT, "frontend", "src", "app", "features", "video-cartoon").replace(os.sep, "/")
BUNDLE_SRC = f"""export {{ drawToon, toonSpec, toonPose, toonMood, TOON_W, TOON_H, TOON_REST, ARM_POSES, runningLeg }} from '{_FE}/cartoon-toon';
export {{ gestureArms }} from '{_FE}/cartoon-act';
export {{ autoBlink }} from '{_FE}/cartoon-body';
export {{ mouthCues, mouthShapeAt, speakingShape }} from '{_FE}/lip-sync';
"""
FPS, W, H = 24, 1080, 1920


def build_overlays_and_thumb(plan, bundle_js, ov_dir, out_thumb, work_tmp):
    thumb = plan["thumbnail"]
    bg_path = os.path.join(PACK_ROOT, thumb["bg"].replace("/", os.sep))
    bg_b64 = base64.b64encode(open(bg_path, "rb").read()).decode("ascii")
    html = r"""<!doctype html><html><head><meta charset="utf-8"></head><body style="margin:0;background:#000">
<script>__BUNDLE__</script>
<script>
const { drawToon, toonSpec, TOON_W, TOON_H } = window.AnimToon;
const PLAN = __PLAN__;

async function sendImg(name, canvas, mime = 'image/png', q = 0.94) {
  await fetch('/save/' + encodeURIComponent(name), { method: 'POST', body: canvas.toDataURL(mime, q) });
}
function makeCanvas(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
function wrapLines(ctx, text, maxW) {
  const words = text.split(/\s+/), lines = []; let cur = '';
  for (const w of words) {
    const test = cur ? cur + ' ' + w : w;
    if (ctx.measureText(test).width > maxW && cur) { lines.push(cur); cur = w; } else cur = test;
  }
  if (cur) lines.push(cur);
  return lines;
}

async function run() {
  // Top Banner
  {
    const c = makeCanvas(1080, 145), ctx = c.getContext('2d');
    const g = ctx.createLinearGradient(0, 15, 0, 125);
    g.addColorStop(0, '#fde047'); g.addColorStop(1, '#f59e0b');
    ctx.fillStyle = g; ctx.strokeStyle = '#111827'; ctx.lineWidth = 8;
    ctx.beginPath(); ctx.roundRect(75, 18, 930, 108, 34); ctx.fill(); ctx.stroke();
    ctx.font = '900 48px "Nirmala UI", sans-serif';
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.lineWidth = 8; ctx.strokeStyle = '#ffffff'; ctx.strokeText(PLAN.top_banner_text, 540, 74);
    ctx.fillStyle = '#b91c1c'; ctx.fillText(PLAN.top_banner_text, 540, 74);
    await sendImg('top_banner.png', c);
  }

  // Captions
  for (let i = 0; i < PLAN.captions.length; i++) {
    const cap = PLAN.captions[i], c = makeCanvas(1080, 340), ctx = c.getContext('2d');
    ctx.font = '700 42px "Nirmala UI", sans-serif';
    const lines = wrapLines(ctx, cap.text, 870);
    const boxH = Math.max(122, lines.length * 56 + 48), boxY = 58;
    ctx.fillStyle = 'rgba(15, 23, 42, 0.90)'; ctx.strokeStyle = '#facc15'; ctx.lineWidth = 6;
    ctx.beginPath(); ctx.roundRect(68, boxY, 944, boxH, 30); ctx.fill(); ctx.stroke();

    ctx.font = '700 28px "Nirmala UI", sans-serif';
    const bw = Math.min(480, ctx.measureText(cap.badge).width + 52);
    ctx.fillStyle = cap.color || '#dc2626'; ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 4;
    ctx.beginPath(); ctx.roundRect(98, boxY - 26, bw, 50, 25); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#ffffff'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(cap.badge, 98 + bw / 2, boxY - 1);

    ctx.font = '700 42px "Nirmala UI", sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    lines.forEach((ln, li) => {
      const ly = boxY + 48 + li * 56 + (lines.length === 1 ? 14 : 0);
      ctx.lineWidth = 7; ctx.strokeStyle = '#000000'; ctx.strokeText(ln, 540, ly);
      ctx.fillStyle = '#ffffff'; ctx.fillText(ln, 540, ly);
    });
    await sendImg(`cap_${String(i).padStart(3, '0')}.png`, c);
  }

  // Comic Stickers
  for (const [id, label, bgCol, fgCol] of PLAN.stickers) {
    const c = makeCanvas(800, 140), ctx = c.getContext('2d');
    ctx.font = '900 40px "Nirmala UI", sans-serif';
    const tw = Math.min(750, ctx.measureText(label).width + 78), x = (800 - tw) / 2;
    ctx.fillStyle = bgCol; ctx.strokeStyle = '#111827'; ctx.lineWidth = 8;
    ctx.beginPath(); ctx.roundRect(x, 22, tw, 96, 48); ctx.fill(); ctx.stroke();
    ctx.fillStyle = fgCol; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(label, 400, 72);
    await sendImg(`${id}.png`, c);
  }

  // 16:9 High-CTR Viral Squad 2.5D Thumbnail
  const bg = await new Promise((res) => { const im = new Image(); im.onload = () => res(im); im.src = 'data:image/png;base64,__BG__'; });
  {
    const th = PLAN.thumbnail;
    const c = makeCanvas(1280, 720), ctx = c.getContext('2d');
    const s = Math.max(1280 / bg.width, 720 / bg.height) * 1.08;
    // Soft 2.5D background depth-of-field so foreground cartoon actors pop sharply
    ctx.save();
    ctx.filter = 'blur(3px) saturate(1.08)';
    ctx.drawImage(bg, (1280 - bg.width * s) / 2, (720 - bg.height * s) / 2 - 20, bg.width * s, bg.height * s);
    ctx.restore();
    ctx.save();
    for (let i = 0; i < 36; i++) {
      const a = (i / 36) * Math.PI * 2;
      ctx.beginPath(); ctx.moveTo(820, 380);
      ctx.lineTo(820 + Math.cos(a) * 1400, 380 + Math.sin(a) * 1400);
      ctx.lineTo(820 + Math.cos(a + 0.09) * 1400, 380 + Math.sin(a + 0.09) * 1400);
      ctx.closePath();
      ctx.fillStyle = i % 2 === 0 ? (th.ray1 || 'rgba(220,38,38,0.34)') : (th.ray2 || 'rgba(250,204,21,0.26)');
      ctx.fill();
    }
    ctx.restore();
    // Warm 2.5D rim-glow behind actors to separate foreground cast from background
    const rim = ctx.createRadialGradient(960, 390, 40, 960, 390, 420);
    rim.addColorStop(0, 'rgba(254,240,138,0.36)'); rim.addColorStop(0.6, 'rgba(251,146,60,0.14)'); rim.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = rim; ctx.fillRect(480, 0, 800, 720);

    const lg = ctx.createLinearGradient(0, 0, 760, 0);
    lg.addColorStop(0, 'rgba(10,12,24,0.92)'); lg.addColorStop(0.65, 'rgba(10,12,24,0.62)'); lg.addColorStop(1, 'rgba(10,12,24,0)');
    ctx.fillStyle = lg; ctx.fillRect(0, 0, 760, 720);

    for (const a of th.actors) {
      const def = PLAN.cast[a.id];
      const spec = toonSpec(def.name, def.role, def.look);
      const sc = a.h / TOON_H;
      ctx.save();
      ctx.shadowColor = 'rgba(0,0,0,0.52)'; ctx.shadowBlur = 24; ctx.shadowOffsetX = -8; ctx.shadowOffsetY = 10;
      ctx.translate(a.x, a.y); ctx.scale(sc, sc); ctx.translate(-TOON_W / 2, -TOON_H);
      drawToon(ctx, spec, {
        turn: a.turn ?? 0.8,
        mouthOpen: true,
        mouth: a.mouth || 'D',
        shut: false,
        lead: a.lead || { up: 1.8, bend: -0.4 },
        back: a.back || { up: 0.5, bend: -1.2 },
        head: a.head ?? 0,
        mood: a.mood || 'laugh',
        hop: 0, forward: 0,
        stride: a.stride ?? null,
        gesture: a.gesture || 'none',
      });
      ctx.restore();
    }

    // Top crimson pill
    ctx.fillStyle = '#dc2626'; ctx.strokeStyle = '#fde047'; ctx.lineWidth = 5;
    ctx.beginPath(); ctx.roundRect(38, 38, 520, 72, 36); ctx.fill(); ctx.stroke();
    ctx.font = '900 36px "Nirmala UI", sans-serif'; ctx.fillStyle = '#ffffff'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(th.pill, 298, 76);

    // 3 Bold Hindi Headline Lines
    const ys = [145, 274, 402];
    const cols = ['#fde047', '#ffffff', '#fb923c'];
    th.lines.forEach((ln, idx) => {
      const txt = typeof ln === 'string' ? ln : ln.text;
      const sz = typeof ln === 'string' ? (idx === 0 ? 96 : 102) : (ln.size || 96);
      const col = typeof ln === 'string' ? cols[idx] : (ln.color || cols[idx]);
      ctx.save(); ctx.font = `900 ${sz}px "Nirmala UI", sans-serif`; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
      ctx.lineJoin = 'round'; ctx.lineWidth = 18; ctx.strokeStyle = '#09090b'; ctx.strokeText(txt, 38, ys[idx]);
      ctx.fillStyle = col; ctx.fillText(txt, 38, ys[idx]); ctx.restore();
    });

    // Bottom yellow punch badge
    ctx.fillStyle = '#facc15'; ctx.strokeStyle = '#111827'; ctx.lineWidth = 6;
    ctx.beginPath(); ctx.roundRect(38, 565, 525, 92, 22); ctx.fill(); ctx.stroke();
    ctx.font = '900 34px "Nirmala UI", sans-serif'; ctx.fillStyle = '#111827'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(th.bottom_badge, 300, 613);

    ctx.strokeStyle = '#facc15'; ctx.lineWidth = 14; ctx.strokeRect(7, 7, 1266, 706);
    await sendImg('__THUMB__', c, 'image/jpeg', 0.94);
  }
  await fetch('/done', { method: 'POST' });
}
run();
</script></body></html>
"""
    html = html.replace("__BUNDLE__", bundle_js).replace("__PLAN__", json.dumps(plan, ensure_ascii=False)).replace("__BG__", bg_b64)
    done = threading.Event()
    activity = [time.time()]  # last time the page asked for or saved anything

    class H(http.server.BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"
        def log_message(self, *a): pass
        def do_GET(self):
            data = html.encode("utf-8")
            self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8"); self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)
        def do_POST(self):
            n = int(self.headers.get("Content-Length", "0"))
            body = self.rfile.read(n).decode("utf-8") if n else ""
            activity[0] = time.time()
            if self.path == "/done": done.set()
            elif self.path.startswith("/save/"):
                name = urllib.parse.unquote(self.path[6:])
                raw = base64.b64decode(body.split(",", 1)[1])
                with open(out_thumb if name == "__THUMB__" else os.path.join(ov_dir, name), "wb") as f:
                    f.write(raw)
            self.send_response(200); self.send_header("Content-Length", "0"); self.end_headers()

    httpd = socketserver.TCPServer(("127.0.0.1", 0), H)
    port = httpd.server_address[1]
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    prof = os.path.join(work_tmp, "_prof_ov"); os.makedirs(prof, exist_ok=True)
    p = subprocess.Popen([CHROME, "--headless=new", "--disable-gpu", "--no-sandbox", f"--user-data-dir={prof}", f"http://127.0.0.1:{port}/"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    # Under heavy CPU load headless Chrome can take minutes to draw every caption card. Keep waiting while it is
    # still saving cards; give up after 180 s with no activity (a fixed 45 s, then 240 s, cap failed under load).
    while not done.wait(timeout=2):
        if time.time() - activity[0] > 180:
            break
    p.terminate(); httpd.shutdown()
    if not done.is_set() or not os.path.exists(out_thumb):
        raise RuntimeError("overlay page stopped for 180 s without finishing (machine overloaded?) - re-run this episode")
    print(f"  Generated {len(plan['captions'])} captions + {len(plan['stickers'])} stickers + Thumbnail ({os.path.getsize(out_thumb)//1024} KB)", flush=True)


HTML_RENDER = r"""<!doctype html>
<html><head><meta charset="utf-8"><style>body{margin:0;background:#000;}</style></head><body>
<canvas id="c" width="1080" height="1920"></canvas>
<script src="/bundle.js"></script>
<script>
const { drawToon, toonSpec, gestureArms, autoBlink, mouthCues, mouthShapeAt, speakingShape, TOON_W, TOON_H } = window.AnimToon;
const PARAMS = new URLSearchParams(location.search);
const F_START = Number(PARAMS.get('start') || 0);
const F_END = Number(PARAMS.get('end') || 10);
const WORKER_ID = Number(PARAMS.get('worker') || 0);
const FPS = 24, W = 1080, H = 1920;

const RMS = __RMS__, DURATION = __DURATION__, PLAN = __PLAN__;
const CUE_LIST = PLAN.captions.map((cap, idx) => ({
  idx, start: cap.start, end: cap.end, speaker: cap.speaker,
  cues: mouthCues(cap.text, cap.start, cap.end),
}));
const CAST = {};
for (const [k, def] of Object.entries(PLAN.cast)) CAST[k] = toonSpec(def.name, def.role, def.look);

function loadImg(url, tries = 4) {
  return new Promise((res, rej) => {
    const go = (left) => {
      const im = new Image();
      im.onload = () => res(im);
      im.onerror = () => left > 1 ? setTimeout(() => go(left - 1), 120) : rej(new Error('Failed img: ' + url));
      im.src = url;
    };
    go(tries);
  });
}
const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
const lerp = (a, b, u) => a + (b - a) * clamp(u, 0, 1);
const smooth = (u) => { u = clamp(u, 0, 1); return u * u * (3 - 2 * u); };

// ---- 2.5D depth, lighting & parallax helpers ----
function makeBlurredBg(img) {
  // Pre-render a half-res soft-blurred copy once per scene for zero-overhead per-frame Depth-of-Field
  const oc = document.createElement('canvas');
  oc.width = 540; oc.height = 960;
  const octx = oc.getContext('2d');
  octx.filter = 'blur(4.5px)';
  octx.drawImage(img, -12, -12, oc.width + 24, oc.height + 24);
  return oc;
}
function sceneLightingKind(relPath) {
  const s = String(relPath || '').toLowerCase();
  if (/(shaadi|pandal|tent|festival)/.test(s)) return 'festive';
  if (/(room|office|cabin|thana|clinic|hospital|shop|class|kitchen)/.test(s)) return 'indoor';
  return 'outdoor';
}
function drawBg25D(ctx, sharpImg, blurImg, zoom = 1.0, panX = 0, panY = 0, shX = 0, shY = 0, dofAlpha = 0.22) {
  // Background plane moves at 0.72x camera parallax relative to the foreground stage
  const bgZoom = 1.035 + (zoom - 1.0) * 0.72;
  const s = Math.max(W / sharpImg.width, H / sharpImg.height) * bgZoom;
  const dw = sharpImg.width * s, dh = sharpImg.height * s;
  const dx = (W - dw) / 2 + panX * (dw - W) * 0.36 + shX * 0.72;
  const dy = (H - dh) / 2 + panY * (dh - H) * 0.36 + shY * 0.72;
  ctx.drawImage(sharpImg, dx, dy, dw, dh);
  if (blurImg && dofAlpha > 0.02) {
    ctx.save();
    ctx.globalAlpha = clamp(dofAlpha, 0, 0.82);
    ctx.drawImage(blurImg, dx, dy, dw, dh);
    ctx.restore();
  }
}
function drawSceneAtmosphere(ctx, kind, dramatic = 0) {
  ctx.save();
  // Ground depth anchor gradient (soft floor shading behind caption band so foreground cast & captions pop)
  const floorG = ctx.createLinearGradient(0, H * 0.64, 0, H);
  floorG.addColorStop(0, 'rgba(0,0,0,0)');
  floorG.addColorStop(0.55, 'rgba(10,12,24,0.12)');
  floorG.addColorStop(1, 'rgba(8,10,20,0.34)');
  ctx.fillStyle = floorG; ctx.fillRect(0, H * 0.64, W, H * 0.36);

  // Scene-matched directional light wash
  if (kind === 'indoor') {
    const lamp = ctx.createRadialGradient(W * 0.50, H * 0.26, 40, W * 0.50, H * 0.44, 860);
    lamp.addColorStop(0, 'rgba(255,224,158,0.16)');
    lamp.addColorStop(0.55, 'rgba(255,200,120,0.05)');
    lamp.addColorStop(1, 'rgba(12,10,26,0.22)');
    ctx.fillStyle = lamp; ctx.fillRect(0, 0, W, H);
  } else if (kind === 'festive') {
    const fest = ctx.createRadialGradient(W * 0.50, H * 0.30, 50, W * 0.50, H * 0.46, 900);
    fest.addColorStop(0, 'rgba(253,224,71,0.16)');
    fest.addColorStop(0.55, 'rgba(244,114,182,0.08)');
    fest.addColorStop(1, 'rgba(18,8,28,0.22)');
    ctx.fillStyle = fest; ctx.fillRect(0, 0, W, H);
  } else {
    // Outdoor golden key-light from upper-left
    const sun = ctx.createRadialGradient(W * 0.16, H * 0.12, 30, W * 0.24, H * 0.24, 980);
    sun.addColorStop(0, 'rgba(255,238,178,0.19)');
    sun.addColorStop(0.55, 'rgba(255,220,145,0.05)');
    sun.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = sun; ctx.fillRect(0, 0, W, H);
  }

  // Subtle cinematic edge vignette (tightens during dramatic shake / speedlines / close-ups)
  const vigA = 0.16 + dramatic * 0.22;
  const vig = ctx.createRadialGradient(W * 0.5, H * 0.48, 340, W * 0.5, H * 0.50, 1080);
  vig.addColorStop(0, 'rgba(0,0,0,0)');
  vig.addColorStop(0.70, `rgba(10,12,24,${(vigA * 0.35).toFixed(3)})`);
  vig.addColorStop(1, `rgba(8,10,20,${vigA.toFixed(3)})`);
  ctx.fillStyle = vig; ctx.fillRect(0, 0, W, H);
  ctx.restore();
}
// Deterministic foreground depth bokeh / floating air motes (moves at 1.35x camera parallax)
const FG_MOTES = Array.from({ length: 16 }, (_, i) => ({
  x: ((i * 197 + 73) % 1080),
  y: 260 + ((i * 251 + 119) % 1160),
  r: 3.5 + (i % 4) * 2.2,
  vx: ((i % 2 === 0 ? 1 : -1) * (6 + (i % 5) * 2.5)),
  vy: -(5 + (i % 4) * 2.8),
  ph: i * 1.13,
}));
function drawForegroundDepth(ctx, t, panX, kind) {
  ctx.save();
  const col = kind === 'festive' ? '254,240,138' : kind === 'indoor' ? '255,228,175' : '255,248,215';
  for (const m of FG_MOTES) {
    const mx = ((m.x + t * m.vx + panX * 260) % (W + 80) + (W + 80)) % (W + 80) - 40;
    const my = 240 + (((m.y + t * m.vy - 240) % 1200) + 1200) % 1200;
    const a = 0.08 + 0.09 * (0.5 + 0.5 * Math.sin(t * 1.8 + m.ph));
    const g = ctx.createRadialGradient(mx, my, 0, mx, my, m.r * 2.4);
    g.addColorStop(0, `rgba(${col},${a.toFixed(3)})`);
    g.addColorStop(1, `rgba(${col},0)`);
    ctx.fillStyle = g;
    ctx.beginPath(); ctx.arc(mx, my, m.r * 2.4, 0, Math.PI * 2); ctx.fill();
  }
  ctx.restore();
}
function drawSpeedlines(ctx, fi) {
  ctx.save(); const cx = W / 2, cy = H * 0.46, rot = (fi % 6) * 0.045;
  for (let i = 0; i < 44; i++) {
    const a = (i / 44) * Math.PI * 2 + rot, r0 = 320 + (i % 3) * 55;
    ctx.beginPath(); ctx.moveTo(cx + Math.cos(a) * r0, cy + Math.sin(a) * r0);
    ctx.lineTo(cx + Math.cos(a - 0.022) * 1350, cy + Math.sin(a - 0.022) * 1350);
    ctx.lineTo(cx + Math.cos(a + 0.022) * 1350, cy + Math.sin(a + 0.022) * 1350);
    ctx.closePath(); ctx.fillStyle = i % 2 === 0 ? 'rgba(220,38,38,0.40)' : 'rgba(250,204,21,0.30)'; ctx.fill();
  }
  ctx.restore();
}
function drawHearts(ctx, t, cx, cy) {
  ctx.save(); ctx.font = 'bold 44px "Segoe UI Emoji", sans-serif'; ctx.textAlign = 'center';
  for (let i = 0; i < 5; i++) {
    const phase = ((t * 0.7 + i * 0.21) % 1);
    ctx.globalAlpha = Math.sin(phase * Math.PI);
    ctx.fillText('❤️', cx + Math.sin(t * 3 + i * 2.1) * 90 + (i - 2) * 55, cy - phase * 260);
  }
  ctx.restore();
}
function drawActor(ctx, id, x, floorY, heightPx, t, seed, opts) {
  const spec = CAST[id];
  const {
    turn = 0, gesture = 'none', mood = 'neutral', speaking = false, mouth = 'X',
    stride = null, blendFrom = null, energy = 0, focus = 0, lightKind = 'outdoor',
  } = opts;

  // 2.5D walk step bounce + RMS speech squash-and-stretch (keeps cartoon feel lively & grounded)
  const walkLift = stride !== null ? Math.abs(Math.sin(stride)) * 11 : 0;
  const speakBounce = speaking ? energy * 7.5 : 0;
  const laughBounce = mood === 'laugh' ? Math.abs(Math.sin(t * 9.5 + seed)) * 6 : 0;
  const liftY = walkLift + speakBounce + laughBounce;
  const shadowScale = clamp(1 - liftY * 0.008, 0.80, 1.0);
  const castDx = lightKind === 'indoor' ? -10 : 18;

  // Multi-layer grounded 2.5D shadow: wide directional cast shadow + tight dark contact AO under shoes
  ctx.save();
  const castRx = heightPx * 0.26 * shadowScale, castRy = heightPx * 0.048 * shadowScale;
  const castG = ctx.createRadialGradient(x + castDx, floorY + 8, castRx * 0.08, x + castDx, floorY + 8, castRx);
  castG.addColorStop(0, 'rgba(8,10,18,0.28)');
  castG.addColorStop(0.65, 'rgba(8,10,18,0.12)');
  castG.addColorStop(1, 'rgba(8,10,18,0)');
  ctx.save(); ctx.translate(x + castDx, floorY + 8); ctx.scale(1, castRy / castRx);
  ctx.fillStyle = castG; ctx.beginPath(); ctx.arc(0, 0, castRx, 0, Math.PI * 2); ctx.fill();
  ctx.restore();

  const aoRx = heightPx * 0.165 * shadowScale, aoRy = heightPx * 0.028 * shadowScale;
  const aoG = ctx.createRadialGradient(x, floorY + 3, aoRx * 0.10, x, floorY + 3, aoRx);
  aoG.addColorStop(0, 'rgba(0,0,0,0.44)');
  aoG.addColorStop(0.65, 'rgba(0,0,0,0.18)');
  aoG.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.save(); ctx.translate(x, floorY + 3); ctx.scale(1, aoRy / aoRx);
  ctx.fillStyle = aoG; ctx.beginPath(); ctx.arc(0, 0, aoRx, 0, Math.PI * 2); ctx.fill();
  ctx.restore();

  // Subtle warm foreground rim-aura behind the active speaker so they read cleanly in 2.5D depth
  if (focus > 0.08) {
    const aura = ctx.createRadialGradient(x, floorY - heightPx * 0.56, heightPx * 0.08, x, floorY - heightPx * 0.56, heightPx * 0.42);
    aura.addColorStop(0, `rgba(255,244,196,${(0.14 * focus).toFixed(3)})`);
    aura.addColorStop(1, 'rgba(255,244,196,0)');
    ctx.fillStyle = aura;
    ctx.beginPath(); ctx.arc(x, floorY - heightPx * 0.56, heightPx * 0.42, 0, Math.PI * 2); ctx.fill();
  }
  ctx.restore();

  let g = gestureArms(gesture, t, seed);
  if (blendFrom && blendFrom.w < 1) {
    // ease the arms from the previous gesture instead of snapping (talk <-> listen, act changes)
    const p = gestureArms(blendFrom.gesture, t, seed), w = blendFrom.w;
    const mix = (a, b) => ({ up: lerp(a.up, b.up, w), bend: lerp(a.bend, b.bend, w) });
    g = { lead: mix(p.lead, g.lead), back: mix(p.back, g.back), head: lerp(p.head, g.head, w) };
  }
  let lead = g.lead, back = g.back, head = g.head;
  if (stride !== null && gesture !== 'slap-swing') {
    const amp = gesture === 'run' ? 0.6 : 0.3, bend = gesture === 'run' ? -1.4 : -0.5;
    lead = { up: 0.35 + amp * Math.sin(stride + Math.PI), bend }; back = { up: 0.35 + amp * Math.sin(stride), bend };
  }
  if (speaking) head += Math.sin(t * 7.2 + seed) * 0.055;
  const pose = {
    turn, mouthOpen: speaking && mouth !== 'X' && mouth !== 'A',
    mouth: speaking ? mouth : (mood === 'laugh' ? 'D' : mood === 'shock' ? 'E' : 'X'),
    shut: autoBlink(t, seed), lead, back, head, mood, hop: 0, forward: 0, stride, gesture,
  };
  const scale = heightPx / TOON_H;
  // Idle breathing + expressive squash-and-stretch on speech peaks / laughs / shock
  const breathe = stride === null ? 1 + 0.009 * Math.sin(t * 2.3 + seed * 3.1) : 1;
  const sq = (speaking ? energy * 0.032 : 0) + (mood === 'laugh' ? Math.sin(t * 14 + seed) * 0.015 : 0);
  const sx = scale * (1 - sq * 0.65);
  const sy = scale * breathe * (1 + sq);
  const lean = stride !== null ? (turn >= 0 ? 0.028 : -0.028) : (mood === 'shock' ? Math.sin(t * 36) * 0.018 : 0);
  ctx.save();
  ctx.translate(x, floorY - liftY);
  if (lean) ctx.rotate(lean);
  ctx.scale(sx, sy);
  ctx.translate(-TOON_W / 2, -TOON_H);
  drawToon(ctx, spec, pose);
  ctx.restore();
}
function popSticker(ctx, img, t, t0, t1, cx = 540, cy = 345, tiltDeg = -3) {
  if (!img || t < t0 || t > t1) return;
  const dt = t - t0, rem = t1 - t;
  let sc = 1.0 + 0.025 * Math.sin(dt * 8);
  if (dt < 0.20) { const u = dt / 0.20; sc = 0.2 + 0.9 * smooth(u) + 0.14 * Math.sin(u * Math.PI); }
  else if (rem < 0.16) sc = Math.max(0.05, rem / 0.16);
  ctx.save(); ctx.translate(cx, cy); ctx.rotate((tiltDeg + Math.sin(dt * 5) * 1.5) * Math.PI / 180); ctx.scale(sc, sc);
  ctx.drawImage(img, -img.width / 2, -img.height / 2); ctx.restore();
}
function speechAt(t, rms) {
  for (const c of CUE_LIST) if (t >= c.start && t <= c.end) return { idx: c.idx, speaker: c.speaker, shape: speakingShape(mouthShapeAt(c.cues, t), rms > 0.065) };
  return { idx: -1, speaker: '', shape: 'X' };
}

// ---- continuity between acts: no popping in/out, no jumping between slots ----
const MOVE_T = 0.5, WALK_T = 0.85, BLEND_T = 0.25;
const actIndexAt = (tt) => { const i = PLAN.acts.findIndex((a) => tt >= a.start && tt < a.end); return i < 0 ? PLAN.acts.length - 1 : i; };
function placed(a, act, ai, tt) {
  // where the plan puts this actor at time tt inside its act (handles x0/x1 moves)
  const span = Math.max(0.1, act.end - act.start), u = clamp((tt - act.start) / span, 0, 1);
  const au = (a.moveFrom !== undefined && a.moveTo !== undefined) ? smooth((tt - a.moveFrom) / Math.max(0.1, a.moveTo - a.moveFrom)) : u;
  return {
    x: a.x0 !== undefined ? lerp(a.x0, a.x1 ?? a.x0, au) : a.x,
    y: a.y0 !== undefined ? lerp(a.y0, a.y1 ?? a.y0, au) : (a.y ?? 1455),
    h: a.h0 !== undefined ? lerp(a.h0, a.h1 ?? a.h0, au) : (a.h ?? 650),
    turn: a.turn ?? 0.8,
  };
}
function linked(i) {
  // previous act shares the place (same background, neither is the outro card) -> characters carry over
  if (i <= 0) return null;
  const p = PLAN.acts[i - 1], c = PLAN.acts[i];
  return (p.bg === c.bg && c.bg !== 'outro' && p.bg !== 'outro') ? p : null;
}
function gestureAt(id, tt) {
  const act = PLAN.acts[actIndexAt(tt)], a = (act.actors || []).find((x) => x.id === id);
  if (!a) return null;
  const s = speechAt(tt, 0.1);
  return s.speaker === id && a.speakGesture ? a.speakGesture : (a.gesture || 'none');
}
function gestureBlend(id, t, now) {
  // look back up to BLEND_T for the last change of gesture and ease from it
  const n = Math.round(BLEND_T * FPS);
  for (let k = 1; k <= n; k++) {
    const g = gestureAt(id, t - k / FPS);
    if (g === null) return null;
    if (g !== now) return { gesture: g, w: smooth((k - 0.5) / n) };
  }
  return null;
}

function turnTarget(a, act, ai, tt) {
  // listeners face whoever is talking (when that speaker is on screen in this act); otherwise the planned turn
  const s = speechAt(tt, 0.1), me = placed(a, act, ai, tt);
  if (s.speaker && s.speaker !== a.id) {
    const si = (act.actors || []).findIndex((x) => x.id === s.speaker);
    if (si >= 0) {
      const sx = placed(act.actors[si], act, si, tt).x;
      if (Math.abs(sx - me.x) > 20) return sx > me.x ? Math.abs(me.turn) : -Math.abs(me.turn);
    }
  }
  return me.turn;
}
function smoothTurn(a, act, ai, t) {
  // average the target over the last 0.3 s inside this act: turning takes a moment instead of flipping
  let sum = 0, n = 0;
  for (let k = 0; k <= 7; k++) { const tt = t - k * 0.043; if (tt < act.start) break; sum += turnTarget(a, act, ai, tt); n++; }
  return n ? sum / n : (a.turn ?? 0.8);
}

function smoothSpeakFocus(id, t) {
  // Smooth 0..1 foreground depth weight when this actor is speaking (no abrupt scale pops)
  let sum = 0;
  for (let k = 0; k < 6; k++) {
    const s = speechAt(t - k * 0.042, 0.1);
    if (s.speaker === id) sum += 1;
  }
  return smooth(sum / 6);
}

async function run() {
  const bgs = {}, bgsBlur = {}, bgKinds = {};
  for (const [k, rel] of Object.entries(PLAN.scenes)) {
    bgs[k] = await loadImg('/asset/' + rel);
    bgsBlur[k] = makeBlurredBg(bgs[k]);
    bgKinds[k] = sceneLightingKind(rel);
  }
  const topBanner = await loadImg('/ov/top_banner.png');
  const capImgs = [];
  for (let i = 0; i < PLAN.captions.length; i++) capImgs.push(await loadImg(`/ov/cap_${String(i).padStart(3, '0')}.png`));
  const stks = {};
  for (const [id] of PLAN.stickers) stks[id] = await loadImg(`/ov/${id}.png`);

  const canvas = document.getElementById('c'), ctx = canvas.getContext('2d');
  const acts = PLAN.acts;

  for (let fi = F_START; fi < F_END; fi++) {
    const t = fi / FPS, rms = RMS[fi] || 0, sp = speechAt(t, rms);
    const act = acts.find((a) => t >= a.start && t < a.end) || acts[acts.length - 1];
    const span = Math.max(0.1, act.end - act.start);
    const u = clamp((t - act.start) / span, 0, 1);

    let shX = 0, shY = 0, shaking = false;
    if (act.shake && (act.shake === true || (t >= act.shake[0] && t <= act.shake[1]))) {
      shaking = true;
      const amp = act.shakeAmp || 9;
      shX = Math.sin(t * 72) * amp; shY = Math.cos(t * 64) * (amp * 0.75);
    }
    const speeding = Boolean(act.speedlines && (act.speedlines === true || (t >= act.speedlines[0] && t <= act.speedlines[1])));
    const camZoom = lerp(act.zoom0 ?? 1.01, act.zoom1 ?? 1.08, smooth(u));
    const camPanX = lerp(act.pan0 ?? -0.08, act.pan1 ?? 0.08, u);
    const lightKind = bgKinds[act.bg] || 'outdoor';
    const dramatic = clamp((shaking ? 0.65 : 0) + (speeding ? 0.55 : 0) + clamp((camZoom - 1.08) * 3, 0, 0.35), 0, 1);
    const dofAlpha = clamp(0.24 + (camZoom - 1.0) * 1.6 + dramatic * 0.38, 0.22, 0.74);

    drawBg25D(ctx, bgs[act.bg], bgsBlur[act.bg], camZoom, camPanX, 0, shX, shY, dofAlpha);
    drawSceneAtmosphere(ctx, lightKind, dramatic);
    if (act.nightTint) { ctx.fillStyle = 'rgba(10,18,45,0.26)'; ctx.fillRect(0, 0, W, H); }
    if (speeding) drawSpeedlines(ctx, fi);
    if (act.hearts) drawHearts(ctx, t, 540, 840);

    // Collect all actors (leaving + active) and draw back-to-front by floorY (true 2.5D painter Z-order)
    const ix = actIndexAt(t), prevAct = linked(ix), dt = t - act.start;
    const energy = clamp((rms - 0.05) * 4.2, 0, 1);
    const drawList = [];

    if (prevAct && dt < WALK_T) {
      (prevAct.actors || []).forEach((p, pi) => {
        if ((act.actors || []).some((c) => c.id === p.id)) return;
        const from = placed(p, prevAct, pi, prevAct.end - 0.001), edge = from.x < 540 ? -300 : W + 300, w = smooth(dt / WALK_T);
        drawList.push({
          id: p.id, x: lerp(from.x, edge, w), y: from.y - 8, h: from.h * 0.985,
          seed: (p.seed ?? (pi + 1) * 1.7),
          opts: { turn: edge < from.x ? -0.85 : 0.85, mood: p.mood || 'neutral', gesture: 'none', speaking: false, mouth: 'X', stride: t * 11 + pi, energy: 0, focus: 0, lightKind },
        });
      });
    }
    for (let ai = 0; ai < (act.actors || []).length; ai++) {
      const a = act.actors[ai];
      if (a.from !== undefined && t < a.from) continue;
      if (a.until !== undefined && t > a.until) continue;
      let { x, y, h } = placed(a, act, ai, t);
      let turn = smoothTurn(a, act, ai, t);
      let walking = false;
      if (prevAct) {
        const pi = (prevAct.actors || []).findIndex((p) => p.id === a.id);
        if (pi >= 0 && dt < MOVE_T) {
          // stays on screen: glide from where it stood to the new spot (walk if it is a real move)
          const from = placed(prevAct.actors[pi], prevAct, pi, prevAct.end - 0.001), w = smooth(dt / MOVE_T);
          if (Math.abs(from.x - x) > 60) { walking = true; turn = x > from.x ? 0.85 : -0.85; }
          x = lerp(from.x, x, w); y = lerp(from.y, y, w); h = lerp(from.h, h, w);
          if (!walking) turn = lerp(smoothTurn(prevAct.actors[pi], prevAct, pi, prevAct.end - 0.001), turn, w);
        } else if (pi < 0 && dt < WALK_T) {
          // new in this act: walk in from the nearer edge
          const edge = x < 540 ? -300 : W + 300;
          x = lerp(edge, x, smooth(dt / WALK_T)); walking = true; turn = x > edge ? 0.85 : -0.85;
        }
      }
      const speaking = sp.speaker === a.id;
      const focus = smoothSpeakFocus(a.id, t);
      // 2.5D depth staging: active speaker subtly steps forward (+12 px floorY, +4% scale) while listeners sit slightly back
      const multi = (act.actors || []).length > 1;
      const depthShiftY = multi ? lerp(-5, 12, focus) : 0;
      const depthScale = multi ? lerp(0.985, 1.042, focus) : 1.0;
      y = Math.min(1482, y + depthShiftY);
      h = h * depthScale;

      const mood = speaking && a.speakMood ? a.speakMood : (a.mood || 'neutral');
      const gesture = speaking && a.speakGesture ? a.speakGesture : (a.gesture || 'none');
      let stride = null;
      if (a.strideSpeed) {
        const active = (a.moveFrom === undefined || t >= a.moveFrom) && (a.moveTo === undefined || t <= a.moveTo);
        if (active) stride = t * a.strideSpeed + (a.stridePhase || ai);
      }
      if (walking && stride === null) stride = t * 11 + ai;
      const blendFrom = stride === null ? gestureBlend(a.id, t, gesture) : null;
      drawList.push({
        id: a.id, x, y, h, seed: (a.seed ?? (ai + 1) * 1.7),
        opts: { turn, mood, gesture, speaking, mouth: sp.shape, stride, blendFrom, energy: speaking ? energy : 0, focus, lightKind },
      });
    }

    // 2.5D stage plane parallax transform (pivoted at floor center so feet stay cleanly above captions)
    drawList.sort((a, b) => a.y - b.y);
    const stageZoom = 1.0 + (camZoom - 1.0) * 0.42;
    const stagePanX = camPanX * 175;
    ctx.save();
    ctx.translate(W / 2 + stagePanX + shX, 1468 + shY);
    ctx.scale(stageZoom, stageZoom);
    ctx.translate(-W / 2, -1468);
    for (const item of drawList) {
      drawActor(ctx, item.id, item.x, item.y, item.h, t, item.seed, item.opts);
    }
    ctx.restore();

    // Foreground depth motes (1.35x parallax layer in front of characters, behind UI chrome)
    drawForegroundDepth(ctx, t, camPanX, lightKind);

    for (const s of (act.stickers || [])) {
      popSticker(ctx, stks[s.id], t, s.t0, s.t1, s.cx ?? 540, s.cy ?? 345, s.tilt ?? -3);
    }

    ctx.drawImage(topBanner, 0, 32);
    if (sp.idx >= 0 && capImgs[sp.idx]) ctx.drawImage(capImgs[sp.idx], 0, 1480);
    ctx.fillStyle = '#ffd01e'; ctx.fillRect(0, 0, W * clamp(t / DURATION, 0, 1), 10);

    const blob = await new Promise((res) => canvas.toBlob(res, 'image/jpeg', 0.91));
    const buf = await blob.arrayBuffer();
    for (let attempt = 0; attempt < 5; attempt++) {
      try {
        const resp = await fetch(`/frame/${WORKER_ID}/${fi}`, { method: 'POST', body: buf });
        if (resp.ok) break;
      } catch (err) {
        if (attempt === 4) throw err;
        await new Promise((r) => setTimeout(r, 80 * (attempt + 1)));
      }
    }
  }
  await fetch(`/done/${WORKER_ID}`, { method: 'POST' });
}
window.onerror = (msg, src, line) => fetch('/err', { method: 'POST', body: `W${WORKER_ID}: ${msg}@${line}` });
run().catch((e) => fetch('/err', { method: 'POST', body: `W${WORKER_ID}: ${e && e.stack || e}` }));
</script></body></html>
"""


def main():
    if len(sys.argv) < 2:
        print("Usage: python render_viral_episode.py <episode_plan.json>")
        sys.exit(1)

    plan = json.load(open(sys.argv[1], encoding="utf-8"))
    ep_dir = os.path.abspath(plan["ep_dir"])
    slug = plan["slug"]
    base_name = plan["output_base_name"]

    ov_dir = os.path.join(ep_dir, "storyboard", "overlays")
    verify_dir = os.path.join(ep_dir, "verify")
    render_dir = os.path.join(ep_dir, "render")
    yt_dir = os.path.join(ep_dir, "youtube_pack")
    for d in (ov_dir, verify_dir, render_dir, yt_dir):
        os.makedirs(d, exist_ok=True)

    env_data = json.load(open(os.path.join(ep_dir, "audio", "audio_env.json"), encoding="utf-8"))
    duration = float(env_data["duration"])
    n_frames = int(math.floor(duration * FPS))
    audio_m4a = os.path.join(ep_dir, "source", "original_audio.m4a")
    out_hd = os.path.join(render_dir, f"{base_name}_HD.mp4")
    out_up = os.path.join(render_dir, f"{base_name}_UploadReady.mp4")
    out_thumb = os.path.join(yt_dir, f"thumbnail_{slug}_16x9.jpg")
    out_meta = os.path.join(yt_dir, "schedule_meta.json")
    qa_sheet = os.path.join(verify_dir, f"qa_{slug}_toon2d.jpg")

    # 1. Bundle AnimStudio AI live frontend engine via esbuild
    os.makedirs(_BUILD, exist_ok=True)
    with open(BUNDLE_ENTRY, "w", encoding="utf-8") as f:
        f.write(BUNDLE_SRC)
    subprocess.run([ESBUILD, BUNDLE_ENTRY, "--bundle", "--format=iife", "--global-name=AnimToon", f"--outfile={BUNDLE_JS}"], check=True)
    bundle_bytes = open(BUNDLE_JS, "rb").read()

    tmp_dir = os.path.join(verify_dir, f"_chunks_{slug}")
    os.makedirs(tmp_dir, exist_ok=True)

    # 2. Overlays + High-CTR Thumbnail
    build_overlays_and_thumb(plan, bundle_bytes.decode("utf-8"), ov_dir, out_thumb, tmp_dir)

    # 3. Write schedule_meta.json for AnimStudio.YouTubeCli
    seo = dict(plan["seo"])
    seo.setdefault("categoryId", "23")
    seo.setdefault("madeForKids", False)
    seo.setdefault("notifySubscribers", True)
    seo.setdefault("language", "hi")
    seo["durationSeconds"] = round(duration, 2)
    seo["width"] = W
    seo["height"] = H
    json.dump(seo, open(out_meta, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    # 4. 16 evenly spaced QA frames across full episode
    qa_secs = [round((i + 0.4) * duration / 16.0, 2) for i in range(16)]
    qa_map = {min(n_frames - 1, int(s * FPS)): s for s in qa_secs}

    html_bytes = (
        HTML_RENDER.replace("__RMS__", json.dumps(env_data["frames"]))
        .replace("__DURATION__", str(duration))
        .replace("__PLAN__", json.dumps(plan, ensure_ascii=False))
        .encode("utf-8")
    )

    n_workers = 4
    step = int(math.ceil(n_frames / float(n_workers)))
    ranges = [(i, i * step, min(n_frames, (i + 1) * step)) for i in range(n_workers)]
    ff_procs, chunk_paths = {}, {}
    done_evts = {i: threading.Event() for i in range(n_workers)}
    counts = {i: 0 for i in range(n_workers)}
    qa_saved, qa_lock = {}, threading.Lock()
    t0 = time.time()

    for i, f0, f1 in ranges:
        cp = os.path.join(tmp_dir, f"chunk_{i:02d}.mp4"); chunk_paths[i] = cp
        ff_procs[i] = subprocess.Popen([
            "ffmpeg", "-y", "-loglevel", "error",
            "-f", "image2pipe", "-vcodec", "mjpeg", "-r", str(FPS), "-i", "-",
            "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-pix_fmt", "yuv420p", cp,
        ], stdin=subprocess.PIPE)

    class ThreadedServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
        daemon_threads = True; allow_reuse_address = True; request_queue_size = 256

    class Handler(http.server.BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"
        def log_message(self, *a): pass
        def _empty(self, code=200): self.send_response(code); self.send_header("Content-Length", "0"); self.end_headers()
        def _bytes(self, ct, data): self.send_response(200); self.send_header("Content-Type", ct); self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)
        def do_GET(self):
            p = self.path.split("?", 1)[0]
            if p == "/favicon.ico": self._empty(204); return
            if p == "/": self._bytes("text/html; charset=utf-8", html_bytes)
            elif p == "/bundle.js": self._bytes("application/javascript", bundle_bytes)
            elif p.startswith("/asset/"):
                fp = os.path.join(PACK_ROOT, urllib.parse.unquote(p[7:]).replace("/", os.sep))
                self._bytes("image/png", open(fp, "rb").read()) if os.path.exists(fp) else self._empty(404)
            elif p.startswith("/ov/"):
                fp = os.path.join(ov_dir, urllib.parse.unquote(p[4:]))
                self._bytes("image/png", open(fp, "rb").read()) if os.path.exists(fp) else self._empty(404)
            else: self._empty(404)
        def do_POST(self):
            n = int(self.headers.get("Content-Length", "0"))
            body = self.rfile.read(n) if n else b""
            parts = self.path.strip("/").split("/")
            if parts[0] == "err":
                print("  [JS ERR]", body.decode("utf-8", "replace"), flush=True)
                for ev in done_evts.values(): ev.set()
            elif parts[0] == "frame":
                wid, fi = int(parts[1]), int(parts[2])
                ff_procs[wid].stdin.write(body); counts[wid] += 1
                if fi in qa_map:
                    with qa_lock: qa_saved[fi] = body
                tot = sum(counts.values())
                if tot == 4 or tot % 500 == 0:
                    print(f"  [{slug}] {tot}/{n_frames} ({tot*100//n_frames}%) | {tot/max(0.1,time.time()-t0):.1f} fps", flush=True)
            elif parts[0] == "done":
                wid = int(parts[1])
                ff_procs[wid].stdin.close(); ff_procs[wid].wait(); done_evts[wid].set()
            self._empty(200)

    httpd = ThreadedServer(("127.0.0.1", 0), Handler)
    port = httpd.server_address[1]
    threading.Thread(target=httpd.serve_forever, daemon=True).start()

    print(f"Rendering [{slug}] ({n_frames} frames, {duration:.2f}s, ₹0 API cost)...", flush=True)
    chrome_procs = []
    for i, f0, f1 in ranges:
        prof = os.path.join(tmp_dir, f"_prof_{i}"); os.makedirs(prof, exist_ok=True)
        chrome_procs.append(subprocess.Popen([
            CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
            "--disable-background-timer-throttling", "--disable-renderer-backgrounding",
            f"--user-data-dir={prof}", f"http://127.0.0.1:{port}/?worker={i}&start={f0}&end={f1}",
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))

    # Wait while frames keep arriving; give up only after STALL_S without a new frame. A fixed 360 s cap cut long
    # episodes short on a loaded machine (EP-221: 69.6 of 92.8 s on every try) because unfinished chunks were concatenated.
    STALL_S = 180
    last_tot, last_change = -1, time.time()
    while not all(e.is_set() for e in done_evts.values()):
        time.sleep(2)
        tot = sum(counts.values())
        if tot != last_tot:
            last_tot, last_change = tot, time.time()
        elif time.time() - last_change > STALL_S:
            break
    for p in chrome_procs: p.terminate()
    httpd.shutdown()
    stalled = [i for i in range(n_workers) if not done_evts[i].is_set()]
    if stalled:
        for i in stalled:
            try:
                ff_procs[i].stdin.close(); ff_procs[i].wait(timeout=30)
            except Exception as ex:
                print(f"  could not close encoder {i}: {ex}", flush=True)
        raise RuntimeError(f"render workers {stalled} stopped sending frames for {STALL_S} s "
                           f"({sum(counts.values())}/{n_frames} frames) - re-run this episode")

    concat_txt = os.path.join(tmp_dir, "concat.txt")
    with open(concat_txt, "w", encoding="utf-8") as f:
        for i in range(n_workers): f.write(f"file '{chunk_paths[i].replace(chr(92), '/')}'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", concat_txt, "-i", audio_m4a, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "copy", "-movflags", "+faststart", "-shortest", out_hd], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", out_hd, "-c:v", "libx264", "-crf", "26", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", out_up], check=True)

    tw, th = 270, 480
    sheet = Image.new("RGB", (4 * tw, 4 * th), (15, 15, 20))
    draw = ImageDraw.Draw(sheet)
    for idx, fi in enumerate(sorted(qa_saved.keys())[:16]):
        im = Image.open(BytesIO(qa_saved[fi])).convert("RGB").resize((tw, th), Image.LANCZOS)
        x, y = (idx % 4) * tw, (idx // 4) * th
        sheet.paste(im, (x, y))
        mm, ss = divmod(int(qa_map[fi]), 60)
        draw.rectangle([x, y, x + 95, y + 28], fill=(0, 0, 0))
        draw.text((x + 8, y + 6), f"{mm:02d}:{ss:02d}", fill=(255, 235, 60))
    sheet.save(qa_sheet, quality=92)
    shutil.rmtree(tmp_dir, ignore_errors=True)
    print(f"DONE [{slug}] in {time.time()-t0:.1f}s! HD={os.path.getsize(out_hd)/1048576:.1f}MB | UP={os.path.getsize(out_up)/1048576:.1f}MB | QA={qa_sheet}", flush=True)


if __name__ == "__main__":
    main()
