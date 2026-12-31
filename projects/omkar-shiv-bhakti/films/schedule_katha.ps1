# Schedules the Bhakti Katha films on OMKAR SHIV Bhakti (07:00 IST). Reads series.json next to this script.
# The YouTube CLI path comes from $env:ANIMSTUDIO_YOUTUBE_CLI or paths.local.json ("youtube_cli"), never from this file.
# Skips any film whose tag ("Bhakti Katha NN") is already in the channel's publications, so it is safe to re-run
# after the YouTube daily quota reset (1:30 PM IST).
param(
    [string]$ChannelId = "UChEkPFnexqQTL0aPqcmwlMw"
)
$root = $PSScriptRoot
$cli = $env:ANIMSTUDIO_YOUTUBE_CLI
if (-not $cli -and (Test-Path "$root\paths.local.json")) { $cli = (Get-Content "$root\paths.local.json" -Raw | ConvertFrom-Json).youtube_cli }
if (-not $cli) { Write-Host "Set ANIMSTUDIO_YOUTUBE_CLI or youtube_cli in paths.local.json." -ForegroundColor Red; exit 1 }
$series = Get-Content "$root\series.json" -Raw -Encoding UTF8 | ConvertFrom-Json

$existing = (dotnet run --no-build --project $cli -- list-publications --channel $ChannelId 2>$null) -join "`n"
if ($LASTEXITCODE -ne 0) { Write-Host "Could not read existing publications; aborting so nothing is duplicated." -ForegroundColor Red; exit 1 }

foreach ($j in $series.films) {
    $d = Join-Path $root $j.slug
    $video = Get-ChildItem "$d\$($j.slug)_*.mp4" -ErrorAction SilentlyContinue | Select-Object -First 1
    if (-not $video -or -not (Test-Path "$d\youtube_pack\schedule_meta.json")) { Write-Host "NOT READY $($j.tag) ($($j.slug))" -ForegroundColor DarkYellow; continue }
    if ($existing -match [regex]::Escape($j.tag)) { Write-Host "SKIP $($j.tag): already on the channel." -ForegroundColor DarkGray; continue }
    Write-Host "`n>>> Scheduling $($j.tag) $($j.slug) for $($j.publishAt)..." -ForegroundColor Cyan
    dotnet run --no-build --project $cli -- schedule `
        --channel $ChannelId `
        --video $video.FullName `
        --thumb "$d\youtube_pack\thumbnail.jpg" `
        --meta "$d\youtube_pack\schedule_meta.json" `
        --publish-at $j.publishAt
    if ($LASTEXITCODE -ne 0) {
        Write-Host "STOPPED at $($j.tag): exit code $LASTEXITCODE. If the error says access expired, reconnect first (see PENDING_UPLOADS.md); if it is the daily quota, re-run after 1:30 PM IST. Finished films are skipped." -ForegroundColor Yellow
        exit $LASTEXITCODE
    }
}
