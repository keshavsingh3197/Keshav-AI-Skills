param([string[]]$Dirs, [string]$AnimStudio = $(if ($env:COMEDY_ANIMSTUDIO) { $env:COMEDY_ANIMSTUDIO } else { Join-Path $PSScriptRoot "..\..\..\..\Keshav-AnimStudio-AI" }))
# Renders each episode and re-renders (up to 3 tries) when the HD video comes out shorter than the source audio.
Set-Location $AnimStudio
$env:PYTHONIOENCODING = "utf-8"
$root = "storage\channel-packs\mrnaveen-2d\episodes"
# "powershell -File x.ps1 -Dirs a,b" passes "a,b" as one string, so split on commas here.
$Dirs = @($Dirs | ForEach-Object { $_ -split ',' } | ForEach-Object { $_.Trim() } | Where-Object { $_ })
foreach ($d in $Dirs) {
  $env_json = "$root\$d\audio\audio_env.json"
  if (-not (Test-Path $env_json)) { "FAIL $d  no audio/audio_env.json"; continue }
  $want = [double](python -c "import json,sys;print(json.load(open(sys.argv[1]))['duration'])" $env_json)
  if ($want -le 0) { "FAIL $d  audio duration unknown"; continue }
  for ($try = 1; $try -le 3; $try++) {
    # Keep each try's output: a failure used to print only "no HD video" and hide the reason.
    $log = "$root\$d\verify\render_log_try$try.txt"
    New-Item -ItemType Directory -Force "$root\$d\verify" | Out-Null
    python ".agent\skills\viral-2d-comedy-factory\scripts\render_viral_episode.py" "$root\$d\storyboard\episode_plan.json" *> $log
    $f = Get-ChildItem "$root\$d\render\*_HD.mp4" -ErrorAction SilentlyContinue | Select-Object -First 1
    if (-not $f) {
      $why = Select-String -Path $log -Pattern '^\w*(Error|Exception):' | Where-Object { $_.Line -notmatch 'ConnectionReset' } | Select-Object -Last 1
      "SHORT $d  no HD video (try $try): $($why.Line)  [log: $log]"
      # Usually headless Chrome competing with another render on this computer: wait, then retry.
      Start-Sleep -Seconds 20
      continue
    }
    $got = [double](ffprobe -v error -show_entries format=duration -of csv=p=0 $f.FullName)
    if ($got -ge $want - 1.0) { "OK   $d  $got s (try $try)"; break }
    "SHORT $d  $got of $want s (try $try)"
  }
}
