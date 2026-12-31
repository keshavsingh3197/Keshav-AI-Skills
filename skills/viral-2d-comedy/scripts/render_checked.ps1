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
    python ".agent\skills\viral-2d-comedy-factory\scripts\render_viral_episode.py" "$root\$d\storyboard\episode_plan.json" 2>&1 | Out-Null
    $f = Get-ChildItem "$root\$d\render\*_HD.mp4" -ErrorAction SilentlyContinue | Select-Object -First 1
    if (-not $f) { "SHORT $d  no HD video (try $try)"; continue }
    $got = [double](ffprobe -v error -show_entries format=duration -of csv=p=0 $f.FullName)
    if ($got -ge $want - 1.0) { "OK   $d  $got s (try $try)"; break }
    "SHORT $d  $got of $want s (try $try)"
  }
}
