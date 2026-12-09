"""
inspect_tutorial_video.py — Comprehensive Frame & Audio Stream Verification
"""

import os
import sys
import subprocess
import json

WORKSPACE_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from media_engine import get_ffmpeg_cmd, get_ffprobe_cmd, inspect_media

video_916 = os.path.join(WORKSPACE_ROOT, "projects", "tutorial_video_studio", "outputs", "productions", "TUT-002-JWT-AUTH", "jwt_authentication_tutorial_2min.mp4")
output_dir = os.path.join(WORKSPACE_ROOT, "projects", "tutorial_video_studio", "outputs", "productions", "TUT-002-JWT-AUTH", "inspection_frames")
os.makedirs(output_dir, exist_ok=True)

ffmpeg = get_ffmpeg_cmd()
ffprobe = get_ffprobe_cmd()

# 1. Technical Stream Audit
info = inspect_media(video_916)
print("=== 9:16 VIDEO STREAM AUDIT ===")
print("Duration:", info.get("duration_seconds"), "seconds")
print("Resolution:", f"{info.get('width')}x{info.get('height')}")
print("FPS:", info.get("fps"))
print("Video Codec:", info.get("video_codec"), "PixFmt:", info.get("pix_fmt"))
print("Audio Codec:", info.get("audio_codec"), "Channels:", info.get("audio_channels"), "Rate:", info.get("audio_sample_rate"))

# 2. Extract inspection frames at key transition timestamps
timestamps = [
    (1.0, "01_scene1_bottleneck"),
    (23.8, "02_trans_ch1_to_ch2"),
    (28.0, "03_scene2_jwt_breakdown"),
    (43.7, "04_trans_scene2_to_scene3"),
    (52.0, "05_scene3_decoded_json"),
    (68.1, "06_trans_scene3_to_scene4"),
    (78.0, "07_scene4_login_issuance"),
    (94.1, "08_trans_scene4_to_scene5"),
    (105.0, "09_scene5_stateless_verify"),
    (120.1, "10_trans_scene5_to_scene6"),
    (126.0, "11_scene6_security_checklist"),
    (135.5, "12_closing_frame")
]

for ts, label in timestamps:
    out_img = os.path.join(output_dir, f"{label}.jpg")
    cmd = ffmpeg + ["-y", "-ss", str(ts), "-i", video_916, "-vframes", "1", "-q:v", "2", out_img]
    subprocess.run(cmd, capture_output=True, check=True)
    print(f"Extracted [{label}] at {ts}s: {os.path.exists(out_img)}")

# 3. Audio volume and clipping detection
cmd_vol = ffmpeg + ["-i", video_916, "-af", "volumedetect", "-f", "null", "-"]
res_vol = subprocess.run(cmd_vol, capture_output=True, text=True)
print("\n=== AUDIO VOLUMEDETECT RESULTS ===")
for line in res_vol.stderr.splitlines():
    if "max_volume:" in line or "mean_volume:" in line:
        print(line.strip())
