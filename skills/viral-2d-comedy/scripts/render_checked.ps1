param([string[]]$Dirs, [string]$AnimStudio = $(if ($env:COMEDY_ANIMSTUDIO) { $env:COMEDY_ANIMSTUDIO } else { Join-Path $PSScriptRoot "..\..\..\..\Keshav-AnimStudio-AI" }))
# Renders each episode and re-renders (up to 3 tries) when the HD video comes out shorter than the source audio.
Set-Location $AnimStudio
$env:PYTHONIOENCODING = "utf-8"
$root = "storage\channel-packs\mrnaveen-2d\episodes"
foreach ($d in $Dirs) {
  $want = [double](python -c "import json,sys;print(json.load(open(sys.argv[1]+'/audio/audio_env.json'))['duration'])" "$root\$d")
  for ($try = 1; $try -le 3; $try++) {
    python ".agent\skills\viral-2d-comedy-factory\scripts\render_viral_episode.py" "$root\$d\storyboard\episode_plan.json" 2>&1 | Out-Null
    $f = Get-ChildItem "$root\$d\render\*_HD.mp4" | Select-Object -First 1
    $got = [double](ffprobe -v error -show_entries format=duration -of csv=p=0 $f.FullName)
    if ($got -ge $want - 1.0) { "OK   $d  $got s (try $try)"; break }
    "SHORT $d  $got of $want s (try $try)"
  }
}
