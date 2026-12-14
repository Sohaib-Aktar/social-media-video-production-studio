"""
generate_jamaati_day03_v2_assets.py — Clean Gemini reference video plates + real
Google Play Store screen + perspective-tracked bedside phone compositing for
Jamaati Post-Launch Day 03 v2 (day-03_v2).
"""

import os
import sys
import subprocess
from typing import List, Tuple

import cv2
import numpy as np

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from media_engine import get_ffmpeg_cmd, inspect_media
from studio_paths import PROJECTS_DIR, REMOTION_DIR

GEMINI_VIDEO = os.path.join(
    PROJECTS_DIR, "jamaati", "references", "gemini_generated_video_36b9c2ed.mp4"
)
PLAYSTORE_SHOT = os.path.join(
    PROJECTS_DIR,
    "jamaati",
    "references",
    "Screenshot_2026-12-13-10-25-58-08_b5a5c5cb02ca09c784c5d88160e2ec24.jpg",
)
LOGO_SOURCE = os.path.join(
    PROJECTS_DIR, "jamaati", "references", "jamaati_play_store_512.png"
)
LIVE_APP_CLIP = os.path.join(
    REMOTION_DIR, "public", "jamaati_day03", "clip_features_swipe_settings.mp4"
)

PUBLIC_STAGE_DIR = os.path.join(REMOTION_DIR, "public", "jamaati_day03_v2")
SCRATCH_DIR = (
    r"C:\Users\aktar\.gemini\antigravity\brain\728959e4-20b6-4866-8000-88e50abf2265"
    r"\scratch\day03_v2"
)


def _run_ffmpeg(args: List[str]) -> None:
    cmd = get_ffmpeg_cmd() + args
    res = subprocess.run(
        cmd, capture_output=True, text=True, encoding="utf-8", errors="replace"
    )
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg failed ({res.returncode}):\n{res.stderr}")


def _load_video_frames(path: str) -> List[np.ndarray]:
    cap = cv2.VideoCapture(path)
    if not cap.isOpened():
        raise RuntimeError(f"Cannot open video: {path}")
    frames: List[np.ndarray] = []
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        frames.append(frame)
    cap.release()
    return frames


def _build_sparkle_mask(frames: List[np.ndarray]) -> np.ndarray:
    """Detect static 4-point Gemini watermark inside bottom-right (x=568..632, y=1128..1192)."""
    h, w = frames[0].shape[:2]
    sample_indices = [idx for idx in (10, 120, 180) if idx < len(frames)]
    crops = [
        cv2.cvtColor(frames[i][1128:1192, 568:632], cv2.COLOR_BGR2GRAY)
        for i in sample_indices
    ]
    min_gray = np.stack(crops, axis=0).min(axis=0)
    local_mask = (min_gray > 50).astype(np.uint8) * 255
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    local_mask = cv2.dilate(local_mask, kernel, iterations=2)
    full_mask = np.zeros((h, w), dtype=np.uint8)
    full_mask[1128:1192, 568:632] = local_mask
    return full_mask


def remove_gemini_sparkle(frame: np.ndarray, sparkle_mask: np.ndarray) -> np.ndarray:
    return cv2.inpaint(frame, sparkle_mask, 6, cv2.INPAINT_TELEA)


def prepare_clean_playstore_screenshot(dst_path: str) -> np.ndarray:
    """Erase floating OS recorder bubble and crop status/nav bars cleanly."""
    img = cv2.imread(PLAYSTORE_SHOT)
    if img is None:
        raise RuntimeError(f"Cannot read screenshot: {PLAYSTORE_SHOT}")
    bg_bgr = img[500, 960].copy()
    img[495:665, 995:1080] = bg_bgr
    cropped = img[120:1820, 0:1080].copy()
    cropped = cv2.copyMakeBorder(
        cropped, 0, 140, 0, 0, cv2.BORDER_CONSTANT, value=[int(bg_bgr[0]), int(bg_bgr[1]), int(bg_bgr[2])]
    )
    cv2.imwrite(dst_path, cropped)
    return cropped


def _make_rounded_emblem_plate(size: int = 72, radius: int = 16) -> Tuple[np.ndarray, np.ndarray]:
    """Load Jamaati 512 emblem, apply rounded mask + 2px muted-gold border (#D8AB58 -> BGR 88,171,216)."""
    logo = cv2.imread(LOGO_SOURCE, cv2.IMREAD_UNCHANGED)
    if logo is None:
        raise RuntimeError(f"Cannot read logo: {LOGO_SOURCE}")
    if logo.shape[2] == 4:
        logo_bgr = logo[:, :, :3]
    else:
        logo_bgr = logo
    resized = cv2.resize(logo_bgr, (size, size), interpolation=cv2.INTER_AREA)

    # Smooth rounded rectangle mask via 4x supersampling
    ss = 4
    s_big = size * ss
    r_big = radius * ss
    mask_big = np.zeros((s_big, s_big), dtype=np.uint8)
    cv2.rectangle(mask_big, (r_big, 0), (s_big - r_big, s_big), 255, -1)
    cv2.rectangle(mask_big, (0, r_big), (s_big, s_big - r_big), 255, -1)
    for cx, cy in [
        (r_big, r_big),
        (s_big - r_big, r_big),
        (r_big, s_big - r_big),
        (s_big - r_big, s_big - r_big),
    ]:
        cv2.circle(mask_big, (cx, cy), r_big, 255, -1)

    alpha = cv2.resize(mask_big, (size, size), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.0

    # Inner erosion to draw crisp 2px muted gold border
    border_big = np.zeros_like(mask_big)
    pad = 2 * ss
    rb2 = max(4, r_big - pad)
    cv2.rectangle(border_big, (pad + rb2, pad), (s_big - pad - rb2, s_big - pad), 255, -1)
    cv2.rectangle(border_big, (pad, pad + rb2), (s_big - pad, s_big - pad - rb2), 255, -1)
    for cx, cy in [
        (pad + rb2, pad + rb2),
        (s_big - pad - rb2, pad + rb2),
        (pad + rb2, s_big - pad - rb2),
        (s_big - pad - rb2, s_big - pad - rb2),
    ]:
        cv2.circle(border_big, (cx, cy), rb2, 255, -1)
    inner_mask = cv2.resize(border_big, (size, size), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.0
    border_ring = np.clip(alpha - inner_mask, 0.0, 1.0)[..., None]

    gold_bgr = np.array([88.0, 171.0, 216.0], dtype=np.float32)
    emblem = resized.astype(np.float32) * (1.0 - border_ring) + gold_bgr * border_ring
    return emblem, alpha[..., None]


def _write_temp_video(frames: List[np.ndarray], path: str, fps: float) -> None:
    h, w = frames[0].shape[:2]
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    writer = cv2.VideoWriter(path, fourcc, fps, (w, h))
    if not writer.isOpened():
        raise RuntimeError(f"Cannot open VideoWriter: {path}")
    for fr in frames:
        writer.write(fr)
    writer.release()


def build_clip1_opening_story(
    clean_frames: List[np.ndarray],
) -> Tuple[str, str]:
    """Frames 0..162: replace AI medallion (f 106..162) with Jamaati emblem, stretch 1.50x to 30fps."""
    emblem_bgr, emblem_alpha = _make_rounded_emblem_plate(size=72, radius=16)
    out_frames: List[np.ndarray] = []

    for idx in range(163):
        fr = clean_frames[idx].copy()
        if idx >= 106:
            patch = fr[878:955, 308:412]
            gray = cv2.cvtColor(patch, cv2.COLOR_BGR2GRAY)
            med_mask_local = (gray > 46).astype(np.uint8) * 255
            k3 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
            med_mask_local = cv2.dilate(med_mask_local, k3, iterations=2)
            full_med_mask = np.zeros(fr.shape[:2], dtype=np.uint8)
            full_med_mask[878:955, 308:412] = med_mask_local
            # Strictly clamp above Bengali text gap (y=955..961)
            full_med_mask[955:, :] = 0
            fr = cv2.inpaint(fr, full_med_mask, 5, cv2.INPAINT_TELEA)

            if idx >= 107:
                ramp = min(1.0, max(0.0, (idx - 107) / 16.0))
                a = emblem_alpha * ramp
                roi = fr[880:952, 324:396].astype(np.float32)
                comp = roi * (1.0 - a) + emblem_bgr * a
                fr[880:952, 324:396] = np.clip(comp, 0, 255).astype(np.uint8)

        up = cv2.resize(fr, (1080, 1920), interpolation=cv2.INTER_LANCZOS4)
        if idx == 24:
            still_path = os.path.join(PUBLIC_STAGE_DIR, "historic_room_still.png")
            cv2.imwrite(still_path, up)
        out_frames.append(up)

    tmp_mp4 = os.path.join(SCRATCH_DIR, "tmp_clip1_24fps.mp4")
    final_mp4 = os.path.join(PUBLIC_STAGE_DIR, "gemini_opening_story_10s.mp4")
    _write_temp_video(out_frames, tmp_mp4, fps=24.0)
    _run_ffmpeg([
        "-y",
        "-i",
        tmp_mp4,
        "-vf",
        "setpts=1.50*PTS,minterpolate=fps=30:mi_mode=blend",
        "-an",
        "-r",
        "30",
        "-c:v",
        "libx264",
        "-crf",
        "16",
        "-preset",
        "medium",
        "-pix_fmt",
        "yuv420p",
        final_mp4,
    ])
    return final_mp4, os.path.join(PUBLIC_STAGE_DIR, "historic_room_still.png")


def build_clip2_handmill_closeup(clean_frames: List[np.ndarray]) -> str:
    """Ping-pong frames 0..75..1 cropped around stone hand-mill, lantern & resting hands."""
    seq = [clean_frames[i] for i in range(76)] + [clean_frames[i] for i in range(74, 0, -1)]
    out_frames = []
    for fr in seq:
        crop = fr[128:1280, 42:690]  # 648x1152 (exact 9:16)
        up = cv2.resize(crop, (1080, 1920), interpolation=cv2.INTER_LANCZOS4)
        out_frames.append(up)

    tmp_mp4 = os.path.join(SCRATCH_DIR, "tmp_clip2_raw.mp4")
    final_mp4 = os.path.join(PUBLIC_STAGE_DIR, "gemini_handmill_closeup_7s.mp4")
    _write_temp_video(out_frames, tmp_mp4, fps=150.0 / 7.0)
    _run_ffmpeg([
        "-y",
        "-i",
        tmp_mp4,
        "-vf",
        "minterpolate=fps=30:mi_mode=blend",
        "-an",
        "-r",
        "30",
        "-c:v",
        "libx264",
        "-crf",
        "16",
        "-preset",
        "medium",
        "-pix_fmt",
        "yuv420p",
        final_mp4,
    ])
    return final_mp4


def _precompute_bedside_tracking(clean_frames: List[np.ndarray]):
    """Extract screen masks + notch-closed 4 corners on frames 213..239 with deg-2 poly smoothing."""
    indices = list(range(213, 240))
    masks: List[np.ndarray] = []
    raw_quads: List[np.ndarray] = []
    toned_plates: List[np.ndarray] = []

    k_close = np.ones((35, 95), dtype=np.uint8)
    k_dil = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))

    # Build soft oval table reflection damper mask centered below phone
    refl_mask = np.zeros((1280, 720), dtype=np.float32)
    cv2.ellipse(refl_mask, (350, 1120), (180, 95), 0, 0, 360, 1.0, -1)
    refl_mask = cv2.GaussianBlur(refl_mask, (81, 81), 0)

    for idx in indices:
        fr = clean_frames[idx].copy()
        gray = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
        m = (gray > 135).astype(np.uint8) * 255
        m[:255, :] = 0
        m[1065:, :] = 0
        m[:, :150] = 0
        m[:, 565:] = 0
        cnts, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        c = max(cnts, key=cv2.contourArea)

        raw_filled = np.zeros((1280, 720), dtype=np.uint8)
        cv2.drawContours(raw_filled, [c], -1, 255, -1)

        # Close any dark UI cutouts along the body/edges while preserving the top speaker notch
        closed = cv2.morphologyEx(raw_filled, cv2.MORPH_CLOSE, np.ones((160, 110), dtype=np.uint8))
        ys_nz = np.where(raw_filled > 0)[0]
        y_top = int(ys_nz.min()) if len(ys_nz) else 260
        merged_mask = closed.copy()
        merged_mask[: y_top + 48, :] = raw_filled[: y_top + 48, :]

        dil = cv2.dilate(merged_mask, k_dil, iterations=2)
        alpha = cv2.GaussianBlur(dil.astype(np.float32) / 255.0, (3, 3), 0)
        masks.append(alpha[..., None])

        # Soften bright nightstand reflection outside screen
        out_damp = refl_mask * (1.0 - alpha)
        fr_f = fr.astype(np.float32)
        fr_f = fr_f * (1.0 - 0.42 * out_damp[..., None])
        toned_plates.append(np.clip(fr_f, 0, 255).astype(np.uint8))

        c2s, _ = cv2.findContours(closed, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        c2 = max(c2s, key=cv2.contourArea)
        pts = c2.reshape(-1, 2).astype(np.float32)
        tl = pts[np.argmin(pts[:, 0] + pts[:, 1])]
        tr = pts[np.argmax(pts[:, 0] - pts[:, 1])]
        br = pts[np.argmax(pts[:, 0] + pts[:, 1])]
        bl = pts[np.argmin(pts[:, 0] - pts[:, 1])]
        raw_quads.append(np.stack([tl, tr, br, bl], axis=0))

    # Smooth 4 corners across the 27 frames with degree-2 polynomial fit
    t_arr = np.arange(len(indices), dtype=np.float64)
    quad_arr = np.stack(raw_quads, axis=0)  # (27, 4, 2)
    smooth_quads = np.zeros_like(quad_arr, dtype=np.float32)
    for corner_i in range(4):
        for coord_i in range(2):
            coeffs = np.polyfit(t_arr, quad_arr[:, corner_i, coord_i], deg=2)
            smooth_quads[:, corner_i, coord_i] = np.polyval(coeffs, t_arr).astype(np.float32)

    return toned_plates, masks, smooth_quads


def _composite_warped_screen(
    plate: np.ndarray,
    alpha: np.ndarray,
    dst_quad: np.ndarray,
    screen_bgr: np.ndarray,
) -> np.ndarray:
    sh, sw = screen_bgr.shape[:2]
    src_pts = np.array(
        [[0.0, 0.0], [sw - 1.0, 0.0], [sw - 1.0, sh - 1.0], [0.0, sh - 1.0]],
        dtype=np.float32,
    )
    mat = cv2.getPerspectiveTransform(src_pts, dst_quad)
    warped = cv2.warpPerspective(
        screen_bgr,
        mat,
        (720, 1280),
        flags=cv2.INTER_AREA,
        borderMode=cv2.BORDER_REPLICATE,
    )
    comp = plate.astype(np.float32) * (1.0 - alpha) + warped.astype(np.float32) * alpha
    up = cv2.resize(np.clip(comp, 0, 255).astype(np.uint8), (1080, 1920), interpolation=cv2.INTER_LANCZOS4)
    return up


def build_clip3_bedside_videos(
    plates: List[np.ndarray],
    masks: List[np.ndarray],
    quads: np.ndarray,
    playstore_img: np.ndarray,
) -> Tuple[str, str]:
    """Create gemini_bedside_live_app.mp4 (5.20s) and gemini_bedside_playstore.mp4 (3.00s)."""
    app_frames = _load_video_frames(LIVE_APP_CLIP)
    if len(app_frames) < 156:
        raise RuntimeError(f"Expected >=156 frames in {LIVE_APP_CLIP}, found {len(app_frames)}")

    n_plates = len(plates)  # 27 (representing original frames 213..239)

    # 3A: Bedside Live App (156 frames @ 30fps = 5.20s)
    # Gentle eased ping-pong along plates 0..26..1 across 156 frames
    out_app: List[np.ndarray] = []
    for t in range(156):
        phase = t / 155.0
        # Smooth sinusoidal curve starting at plate 0 -> peak 26 at mid -> back cleanly
        u = 0.5 * (1.0 - np.cos(2.0 * np.pi * phase))
        p_idx = int(round(u * (n_plates - 1)))
        p_idx = max(0, min(n_plates - 1, p_idx))
        out_app.append(_composite_warped_screen(plates[p_idx], masks[p_idx], quads[p_idx], app_frames[t]))

    tmp_app = os.path.join(SCRATCH_DIR, "tmp_bedside_live_app.mp4")
    final_app = os.path.join(PUBLIC_STAGE_DIR, "gemini_bedside_live_app.mp4")
    _write_temp_video(out_app, tmp_app, fps=30.0)
    _run_ffmpeg([
        "-y", "-i", tmp_app,
        "-an", "-r", "30",
        "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p",
        final_app,
    ])

    # 3B: Bedside Real Play Store Screen (90 frames @ 30fps = 3.00s)
    # Smooth push-in 0 -> 26 over first 75 frames, hold final clean closer frame for last 15 frames
    out_ps: List[np.ndarray] = []
    for t in range(90):
        if t < 75:
            s = t / 74.0
            eased = s * s * (3.0 - 2.0 * s)
            p_idx = int(round(eased * (n_plates - 1)))
        else:
            p_idx = n_plates - 1
        out_ps.append(_composite_warped_screen(plates[p_idx], masks[p_idx], quads[p_idx], playstore_img))

    tmp_ps = os.path.join(SCRATCH_DIR, "tmp_bedside_playstore.mp4")
    final_ps = os.path.join(PUBLIC_STAGE_DIR, "gemini_bedside_playstore.mp4")
    _write_temp_video(out_ps, tmp_ps, fps=30.0)
    _run_ffmpeg([
        "-y", "-i", tmp_ps,
        "-an", "-r", "30",
        "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p",
        final_ps,
    ])

    return final_app, final_ps


def main() -> None:
    os.makedirs(PUBLIC_STAGE_DIR, exist_ok=True)
    os.makedirs(SCRATCH_DIR, exist_ok=True)

    print("Loading Gemini reference video frames...")
    raw_frames = _load_video_frames(GEMINI_VIDEO)
    sparkle_mask = _build_sparkle_mask(raw_frames)
    clean_frames = [remove_gemini_sparkle(f, sparkle_mask) for f in raw_frames]

    playstore_path = os.path.join(PUBLIC_STAGE_DIR, "playstore_jamaati_clean.png")
    playstore_img = prepare_clean_playstore_screenshot(playstore_path)

    print("Building Clip 1 (Opening Room + 33·33·34 Calligraphy with Jamaati Emblem)...")
    clip1_path, still_path = build_clip1_opening_story(clean_frames)

    print("Building Clip 2 (Stone Hand-Mill & Lantern Close-up)...")
    clip2_path = build_clip2_handmill_closeup(clean_frames)

    print("Precomputing bedside phone perspective tracking (deg-2 poly fit)...")
    plates, masks, quads = _precompute_bedside_tracking(clean_frames)

    print("Building Clips 3A & 3B (3D Bedside Live App + Real Google Play Store)...")
    clip3a_path, clip3b_path = build_clip3_bedside_videos(plates, masks, quads, playstore_img)

    for p in (clip1_path, clip2_path, clip3a_path, clip3b_path):
        info = inspect_media(p)
        print(f"OK {os.path.basename(p)}: {info['width']}x{info['height']} @ {info['fps']}fps, {info['duration_seconds']:.3f}s")
    print("OK still:", still_path, "| playstore:", playstore_path)


if __name__ == "__main__":
    main()
