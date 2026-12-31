# KESHAV ANIM FF — channel plan

Channel: **KESHAV ANIM FF** · `@keshav-anim-ff` · `UC9k7WYGuPndYSpmdTUWr7eA`
(also called "Case of NM / NMFF" in voice notes). Uploads go through AnimStudio's YouTube CLI, which checks
channel ownership and posts each video as private + native YouTube schedule. Upload quota is about 5 videos a day
(resets 13:30 IST).

## Posting slots (IST) — one series per slot, never mixed

| Slot  | Series | Format | Made with | Scheduled up to |
|-------|--------|--------|-----------|-----------------|
| 12:30 | **POV Safety** — "aap kya karoge?" safety shorts | Short, 9:16, 60–80 s | `build.py` (this repo) | 17 Jan 2027 (EP-17) |
| 19:00 | **Viral 2D Comedy** | Short, 9:16 | AnimStudio comedy workspace | 20 Feb 2027 (EP-53) |
| 21:00 | **Raat Ki Kahaani** — family thriller/drama stories with a safety lesson | Long video, 16:9, 4–8 min | `longform.py` + `stories.py` (this repo) | 6 Jan 2027 (RK-05), queued 31 Dec |

Pick the next free date in a slot; check with `list-publications` (it shows only the latest 25 items, sorted by
schedule, so older series can be hidden) and with `series_manifest.json`.

## House rules (all series)

- Characters speak the story; a narrator appears only at the very end (lesson + "comment karo").
- Genres rotate: thriller, horror, suspense, drama, emotion. Don't repeat one structure for several episodes in a row.
- Voices: Gemini TTS through AnimStudio (`tts-batch`), key from AnimStudio's MongoDB key pool. edge-tts only for
  labelled previews that are never uploaded.
- Sound: voices plus **real recorded effects only** (`sfx.py`): files in `sfx/<kind>/` (owner downloads, list in
  `sfx/NEEDED.md`) or the CC0 rain/thunder/impact files from Keshav-AI-Skills (Rangmanch). Never generated sounds.
  Backgrounds get a bed automatically (rain, crowd, river, traffic...); a kind with no file stays silent.
- Every safety fact must be correct; stories and characters are fictional and say so in the description.
- Nothing is uploaded without the owner watching it first and saying "schedule".

## Commands

```powershell
python -u build.py ep12_peeke_mat_chalao          # render a POV short  -> out/<slug>/short.mp4
python -u longform.py rk01_gps_shortcut_underpass  # render a long story -> out/<slug>/video.mp4 + thumb.jpg
python -u longform.py --stills                     # quick layout stills, no voices
```

Schedule (from this folder):

```powershell
dotnet run --no-build --project D:/GITHUB/Keshav-AnimStudio-AI/backend/AnimStudio.YouTubeCli -- schedule --channel UC9k7WYGuPndYSpmdTUWr7eA --video out/<slug>/video.mp4 --thumb out/<slug>/thumb.jpg --meta out/<slug>/schedule_meta.json --publish-at 2027-01-03T21:00:00+05:30
```

## Raat Ki Kahaani queue (21:00 IST)

| # | Slug | Story | Genre | Publish | Storyboard |
|---|------|-------|-------|---------|------------|
| RK-01 | rk01_gps_shortcut_underpass | GPS shortcut into a flooded underpass | thriller | 2 Jan 2027 | — |
| RK-02 | rk02_aag_9th_floor | Fire on the 6th floor, family on the 9th | thriller/emotion | 3 Jan 2027 | storyboards/rk02_aag_9th_floor.md |
| RK-03 | rk03_highway_pe_madad | Highway loot trap, "help" at 1:10 am | suspense | 4 Jan 2027 | storyboards/rk03_highway_pe_madad.md |
| RK-04 | rk04_darwaze_pe_dastak | Fake "bijli wala" at midnight, Insta post slip | horror/suspense | 5 Jan 2027 | storyboards/rk04_darwaze_pe_dastak.md |
| RK-05 | rk05_nadi_mein_dost | Friend drowning in a river, reach-throw-don't-go | emotion/drama | 6 Jan 2027 | storyboards/rk05_nadi_mein_dost.md |
| RK-06 | rk06_lift_mein_band | Lift stuck between floors, elderly neighbour panics | suspense | 7 Jan 2027 (upload 1 Jan) | storyboards/rk06_lift_mein_band.md |
| RK-07 | rk07_mele_mein_gudiya | Gudiya lost at the Dussehra mela, stranger with balloons | emotion/suspense | 8 Jan 2027 (upload 1 Jan) | storyboards/rk07_mele_mein_gudiya.md |
| RK-08 | rk08_angithi_wali_raat | Coal angithi in a closed room, carbon monoxide | horror/suspense (winter) | 9 Jan 2027 (render + upload 1 Jan) | storyboards/rk08_angithi_wali_raat.md |
| RK-09 | rk09_kohre_mein_expressway | Dense fog, overtaking, pile-up, get out behind the barrier | thriller (winter) | 10 Jan 2027 (render + upload 1 Jan) | storyboards/rk09_kohre_mein_expressway.md |
| RK-10 | rk10_loan_app_ka_jaal | Instant-loan app blackmail, tell parents, 1930 | emotion/drama | 11 Jan 2027 (render + upload 2 Jan) | storyboards/rk10_loan_app_ka_jaal.md |
| RK-11 | rk11_bucket_mein_rod | Immersion rod shock, main switch first, CPR | thriller (winter) | 12 Jan 2027 (render + upload 2 Jan) | storyboards/rk11_bucket_mein_rod.md |

Voices for RK-02 onward use `POV_TTS_MODEL=gemini-3.8-flash-lite-tts POV_TTS_LIMIT=400` (AnimStudio's own cap is 90/day).
Google's lite-voice quota is about 60–70 lines a day and resets with YouTube's at 13:30 IST, so plan ~2 stories a day.
