---
name: viral-2d-comedy-factory
description: >-
  End-to-end ₹0-API Viral Squad Smooth-2D Comedy Shorts factory and direct native YouTube scheduler
  for Keshav AnimStudio AI (KESHAV ANIM FF / UC9k7WYGuPndYSpmdTUWr7eA and any connected channel).
  Use when creating, batch-rendering, QA-verifying, or directly scheduling 2D animated Hindi/Desi
  comedy Shorts from YouTube links or scripts using AnimStudio AI's seamless vector skeletal engine
  (raccoon/Rocket, masked-doom/Doom, tung-tung, tree-kid/Groot, sheru, elder/Tauji, woman/Didi,
  king/Daroga), permanent 12-scene Desi 2D vault, Chrome Canvas Nirmala UI captions & High-CTR
  thumbnails, and AnimStudio.YouTubeCli (zero browser clicking, zero 50 MiB limit, native YouTube schedule).
---

# Viral 2D Comedy Factory (₹0 API Cost + Direct YouTube CLI)

A fast, permanent, zero-API-cost pipeline that turns any viral Desi comedy Short (or original script) into a seamless **1080×1920, 24 fps Smooth-2D Skeletal Animated Short** + **High-CTR 16:9 Thumbnail** and schedules it natively onto YouTube in ~90 seconds total — with **zero Gemini API credits spent** and **zero browser clicking**.

---

## Core Assets & Tools

| Component | Path |
| :--- | :--- |
| **AnimStudio Smooth-2D Engine** | `frontend/src/app/features/video-cartoon/cartoon-toon.ts`, `cartoon-act.ts`, `cartoon-body.ts`, `lip-sync.ts` |
| **Permanent 12-Scene Desi Vault** | `storage/channel-packs/mrnaveen-2d/scenes/` (`ep01_jijaji/` + `expansion/`) |
| **Channel Manifest (Episodes Log)** | `storage/channel-packs/mrnaveen-2d/channel_manifest.json` |
| **Engine Bundle Entry** | `.agent/skills/viral-2d-comedy-factory/scripts/bundle_toon_entry.ts` |
| **Audio & Transcript Prep** | `.agent/skills/viral-2d-comedy-factory/scripts/prep_episode_audio.py` |
| **Data-Driven Episode Renderer** | `.agent/skills/viral-2d-comedy-factory/scripts/render_viral_episode.py` |
| **Direct YouTube Native CLI** | `backend/AnimStudio.YouTubeCli/AnimStudio.YouTubeCli.csproj` |

### Default Target Channel
- **Channel:** `KESHAV ANIM FF` (`@keshav-anim-ff`)
- **Channel ID:** `UC9k7WYGuPndYSpmdTUWr7eA`
- **Owner UserId (MongoDB):** `6a6ae3f1d0797d6459bdc65f`
- **Peak IST Schedule Slots:** `19:00` (`7:00 PM IST` evening viral peak — 1/day default; add `12:30` IST lunchtime peak for 2/day bursts)

---

## Built-In Seamless Smooth-2D Viral Squad Cast

Always use AnimStudio AI's procedural smooth-limb vector roles (zero cutout seams, planted feet while speaking, true 3/4 turns, natural eye blinking, 9-viseme Hindi Devanagari lip-sync):

| Role (`ToonRole`) | Iconic Vibe / Archetype | Typical Casting & `look` Examples |
| :--- | :--- | :--- |
| `raccoon` | Rocket-vibe street-smart hero | Lead Naveen / Sala / Painter / Dulha / Conductor (`"white shirt, blue jeans"`, `"yellow kurta, maroon trousers"`, `"blue kurta, grey trousers"`) |
| `masked-doom` | Desi Masked Doom stylish boss/rival | Jija Ji / Khatarnak Maalik Papa / Rich Boss / Judge (`"white jacket, black trousers, black sunglasses"`, `"black coat, black trousers, black sunglasses"`) |
| `tung-tung` | Tung Tung Sahur log mascot (with bat!) | Thekedar / Funny Uncle / Mohalla Dost / Conductor Helper (`"brown"`) |
| `tree-kid` | Baby Groot-vibe sapling buddy | Chhotu Mazdoor / Gali Kid / Sidekick (`"brown"`) |
| `sheru` | Golden Desi dog buddy (red collar + bell) | Village Guard Dog / Sidekick (`"orange"`) |
| `elder` | Tauji / Sasur Ji / Pitaji (Gandhi cap!) | Village Elder (`"white kurta, white lungi, cap, moustache"`) |
| `woman` | Didi / Sweety / Amma / Wife / Bahu | Female Lead (`"maroon saree"`, `"pink saree"`, `"green saree"`, `"red saree"`) |
| `king` | Khaki Police Daroga / Judge / Officer | Authority Figure (`"khaki police uniform, moustache, black sunglasses"`) |
| `scholar` | Everyday Desi youth / bystander | Extra Villager / Passenger (`"orange shirt, blue jeans"`) |

### Permanent 12-Scene Desi 2D Vault (`storage/channel-packs/mrnaveen-2d/scenes/`)
- `scenes/ep01_jijaji/place - Village Car Lane.png`
- `scenes/ep01_jijaji/place - Village Gali.png`
- `scenes/ep01_jijaji/place - Village Gali Mid.png`
- `scenes/ep01_jijaji/place - House Aangan Courtyard.png`
- `scenes/ep01_jijaji/place - Meme Laugh Outro.png`
- `scenes/expansion/place - Under Construction House.png`
- `scenes/expansion/place - Shaadi Tent Pandal.png`
- `scenes/expansion/place - Village Bus Stand.png`
- `scenes/expansion/place - Desi Charpai Room.png`
- `scenes/expansion/place - Boss Office Cabin.png`
- `scenes/expansion/place - Village Police Thana.png`
- `scenes/expansion/place - Village Chowk Tea Stall.png`

---

## Step-by-Step Production & Scheduling Runbook

### 1. Download Original Audio + Hindi Auto-Captions (`yt-dlp`)
```powershell
$epDir = "d:\GITHUB\Keshav-AnimStudio-AI\storage\channel-packs\mrnaveen-2d\episodes\<ep_slug>"
New-Item -ItemType Directory -Force -Path "$epDir\source" | Out-Null
yt-dlp --no-warnings -f "bestaudio[ext=m4a]/bestaudio" -o "$epDir\source\original_audio.%(ext)s" "<YOUTUBE_URL>"
yt-dlp --no-warnings --write-auto-sub --sub-lang hi-orig,hi --skip-download --sub-format vtt -o "$epDir\source\subs.%(ext)s" "<YOUTUBE_URL>"
```

### 2. Extract 24-fps RMS Envelope & Clean Hindi Transcript
```powershell
python ".agent\skills\viral-2d-comedy-factory\scripts\prep_episode_audio.py" "$epDir"
```
This writes `<epDir>\audio\audio_env.json` and `<epDir>\storyboard\raw_vtt_cues.json` and prints the clean timestamped Hindi dialogue.

### 3. Author `episode_plan.json`
Write `<epDir>\storyboard\episode_plan.json` specifying:
- `ep_dir`, `slug`, `ep_tag` (e.g. `"EP-04"`), `top_banner_text`, `output_base_name`
- `cast`: map of actor keys to `{ "name", "role", "look" }`
- `captions`: curated, clean Devanagari lines with `start`, `end`, `speaker`, `badge`, `color`, `text`
- `stickers`: `[id, label, bgColor, textColor]` comic pop-ups
- `scenes`: named paths relative to `storage/channel-packs/mrnaveen-2d/`
- `acts`: ordered timestamped choreography segments (`start`, `end`, `bg`, `zoom0`, `zoom1`, `pan0`, `pan1`, optional `speedlines`, `shake`, `hearts`, `nightTint`, `stickers`, and `actors` with positions, heights, 3/4 `turn`, `mood`, `gesture`, `stride`, `x0->x1` walks/runs)
- `thumbnail`: `bg`, `pill`, `lines` (3 bold Hindi headline lines), `bottom_badge`, and `actors`
- `seo`: `title` (<= 100 chars), `description`, `tags`, `categoryId` (`"23"` Comedy), `language` (`"hi"`), `projectId`

### 4. Render Full HD MP4, Thumbnail & QA Sheet (₹0 API Cost, ~65s)
```powershell
python ".agent\skills\viral-2d-comedy-factory\scripts\render_viral_episode.py" "$epDir\storyboard\episode_plan.json"
```
Outputs:
- `<epDir>\render\<output_base_name>_HD.mp4` (`1080×1920`, `24 fps`, `h264 + aac`, exact audio duration)
- `<epDir>\render\<output_base_name>_UploadReady.mp4` (`< 50 MiB` compact copy)
- `<epDir>\youtube_pack\thumbnail_<slug>_16x9.jpg` (`1280×720` High-CTR thumbnail)
- `<epDir>\youtube_pack\schedule_meta.json` (ready for `AnimStudio.YouTubeCli`)
- `<epDir>\verify\qa_<slug>_toon2d.jpg` (`4×4` 16-frame contact sheet)

### 5. Mandatory Visual QA Gate
Always inspect BOTH `thumbnail_<slug>_16x9.jpg` and `qa_<slug>_toon2d.jpg` using `read_file` before scheduling:
- Zero clipped Hindi text or Devanagari matra corruption (rendered via Chrome Canvas `Nirmala UI`).
- Characters properly grounded on `floorY` (no vertical bounce while talking, smooth 3/4 turns, clean spacing).
- Thumbnail text readable on mobile with zero pill/border overflow.

### 6. Direct Native YouTube Schedule via `AnimStudio.YouTubeCli`
First check existing scheduled dates so slots never collide:
```powershell
$cli = "d:\GITHUB\Keshav-AnimStudio-AI\backend\AnimStudio.YouTubeCli\AnimStudio.YouTubeCli.csproj"
dotnet run --no-build --project $cli -- list-channels
dotnet run --no-build --project $cli -- list-publications --channel UC9k7WYGuPndYSpmdTUWr7eA
```
If the target channel shows `NEEDS_RECONNECT`, reconnect once via official Google OAuth PKCE:
```powershell
dotnet run --no-build --project $cli -- connect --user 6a6ae3f1d0797d6459bdc65f --timeout 600
```
Schedule the Full HD MP4 + custom thumbnail natively on YouTube (`private` + `publishAt` — auto-publishes even when PC is off!):
```powershell
dotnet run --no-build --project $cli -- schedule `
  --channel UC9k7WYGuPndYSpmdTUWr7eA `
  --video "<epDir>\render\<output_base_name>_HD.mp4" `
  --thumb "<epDir>\youtube_pack\thumbnail_<slug>_16x9.jpg" `
  --meta "<epDir>\youtube_pack\schedule_meta.json" `
  --publish-at "2027-01-02T19:00:00+05:30"
```
Finally, append the new episode (with `youtube_video_id` and `scheduled_ist`) into `storage/channel-packs/mrnaveen-2d/channel_manifest.json`.

---

## Guardrails & Best Practices
- **Zero paid API spend by default:** Never call Gemini image/video models unless the user explicitly enables paid AI credits.
- **Channel ownership safety:** `AnimStudio.YouTubeCli` always runs `VerifyChannelOwnershipAsync` before uploading any byte. Never bypass it.
- **YouTube daily upload quota:** Each `videos.insert` + `thumbnails.set` costs ~1,650 of YouTube's default 10,000 daily API quota units (~5–6 uploads/day max per Google Cloud OAuth project). Keep daily batches to <= 5 uploads/day (or spread remaining uploads to the next PT quota reset at 1:30 PM IST).
- **Never leak secrets:** MongoDB connection strings, OAuth secrets, and `Encryption:DataKey` stay strictly in `dotnet user-secrets` (`animstudio-ai-local`) and are never printed or committed.
