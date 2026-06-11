# build.ps1 — Ghep voiceover vao tung scene roi noi thanh full_video.mp4
# Chay trong PowerShell tai thu muc LAB:
#   .\build.ps1

$ErrorActionPreference = "Stop"

# ── Paths ─────────────────────────────────────────────────────────────────────
$OUTPUT_DIR   = "output\scenes_merged"
$CONCAT_FILE  = "output\concat_list.txt"
$FINAL_OUTPUT = "output\full_video.mp4"

New-Item -ItemType Directory -Force -Path $OUTPUT_DIR | Out-Null
New-Item -ItemType Directory -Force -Path "output"    | Out-Null

# ── Scene map: name | video path | audio path ─────────────────────────────────
$SCENES = @(
    @("S1_Hook",          "media\videos\s1_hook\1080p60\S1_Hook.mp4",                 "audio\s1_vo.mp3"),
    @("S2_ProblemSetup",  "media\videos\s2_problem\1080p60\S2_ProblemSetup.mp4",      "audio\s2_vo.mp3"),
    @("S3_BigShift",      "media\videos\s3_shift\1080p60\S3_BigShift.mp4",            "audio\s3_vo.mp3"),
    @("S4_Building",      "media\videos\s4_building\1080p60\S4_Building.mp4",         "audio\s4_vo.mp3"),
    @("S5_Planning",      "media\videos\s5_planning\1080p60\S5_Planning.mp4",         "audio\s5_vo.mp3"),
    @("S6_Evaluating",    "media\videos\s6_s7_s8\1080p60\S6_Evaluating.mp4",          "audio\s6_vo.mp3"),
    @("S7_Improving",     "media\videos\s6_s7_s8\1080p60\S7_Improving.mp4",           "audio\s7_vo.mp3"),
    @("S8_Closing",       "media\videos\s6_s7_s8\1080p60\S8_Closing.mp4",             "audio\s8_vo.mp3")
)

# ── Step 1: Ghep voiceover vao tung scene ─────────────────────────────────────
Write-Host "`n=== Step 1: Merging voiceover into each scene ===" -ForegroundColor Cyan

foreach ($scene in $SCENES) {
    $name  = $scene[0]
    $video = $scene[1]
    $audio = $scene[2]
    $out   = "$OUTPUT_DIR\$name.mp4"

    Write-Host "  Processing $name..." -NoNewline

    if (!(Test-Path $video)) {
        Write-Host " ERROR" -ForegroundColor Red
        Write-Error "Video not found: $video"
        exit 1
    }
    if (!(Test-Path $audio)) {
        Write-Host " ERROR" -ForegroundColor Red
        Write-Error "Audio not found: $audio"
        exit 1
    }

    ffmpeg -y `
        -i $video `
        -i $audio `
        -c:v copy `
        -c:a aac -b:a 192k `
        -map 0:v:0 -map 1:a:0 `
        -shortest `
        $out `
        -loglevel warning

    Write-Host " Done" -ForegroundColor Green
}

# ── Step 2: Tao concat list ───────────────────────────────────────────────────
Write-Host "`n=== Step 2: Creating concat list ===" -ForegroundColor Cyan

$concatContent = ""
foreach ($scene in $SCENES) {
    $name = $scene[0]
    # ffmpeg concat can dung forward slash
    $concatContent += "file 'scenes_merged/$name.mp4'`n"
}
Set-Content -Path $CONCAT_FILE -Value $concatContent -Encoding UTF8

Write-Host "  concat_list.txt created ($($SCENES.Count) entries)" -ForegroundColor Green

# ── Step 3: Noi tat ca scenes ─────────────────────────────────────────────────
Write-Host "`n=== Step 3: Concatenating all scenes ===" -ForegroundColor Cyan

ffmpeg -y `
    -f concat `
    -safe 0 `
    -i $CONCAT_FILE `
    -c:v libx264 -crf 18 -preset slow `
    -c:a aac -b:a 192k `
    $FINAL_OUTPUT `
    -loglevel warning

# ── Done ──────────────────────────────────────────────────────────────────────
Write-Host "`n=== DONE ===" -ForegroundColor Green
Write-Host "Output: $FINAL_OUTPUT" -ForegroundColor Yellow

# In duration
$ffprobeOut = ffprobe -v quiet -show_entries format=duration `
    -of default=noprint_wrappers=1:nokey=1 $FINAL_OUTPUT 2>$null
if ($ffprobeOut) {
    $dur = [math]::Round([double]$ffprobeOut)
    $min = [math]::Floor($dur / 60)
    $sec = $dur % 60
    Write-Host "Total duration: ${min}m ${sec}s" -ForegroundColor Yellow
}