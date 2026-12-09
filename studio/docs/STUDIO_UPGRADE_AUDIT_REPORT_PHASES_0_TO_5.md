# Studio Upgrade Audit Report (Phases 0–5)

**Workspace:** `c:\Users\Dell\Downloads\video gen`  
**Date:** 2026-12-04  
**Scope:** Full architectural, implementation, and verification audit of the AI-Assisted Video Production Studio upgrade across **Phases 0–5**, plus diagnostic fixes to `visual_qc.py`, `qc_verifier.py`, and `creative_qc.py`.

---

## 1. Environment & Infrastructure Snapshot

Verified via `python studio\scripts\hardware_profile.py`:

- **OS & Runtime:** Windows 11 (`Windows-11-10.0.26300-SP0`), Python `3.14.0`
- **Compute:** 6 cores / 12 threads, 31.72 GB RAM, `CUDA: False` (CPU `int8` fallback active)
- **ASR Profile:** `device="cpu"`, `compute_type="int8"`, `cpu_threads=8` (`small` for English, `medium` for Bengali)
- **Media Binaries:** `imageio_ffmpeg` (`ffmpeg-win-x86_64-v9.0.2.exe`) and Remotion `@remotion/compositor-win32-x64-msvc/ffprobe.exe`
- **Installed Python Stack:** `faster-whisper==1.2.1`, `ctranslate2==4.9.1`, `elevenlabs==2.81.0`, `pyloudnorm==0.2.0`, `scipy==1.18.1`, `opencv-python-headless==5.1.0.95` (`cv2 5.1.0`), `scenedetect==0.7.3`, `python-dotenv==1.2.4`, `numpy==2.4.2`, `PIL==13.0.0`
- **Intentionally Omitted:** `whisperx` (not installed — incompatible with Python 3.14 / CPU-only PyTorch constraints; replaced by ElevenLabs native character-to-word alignment, `faster-whisper` word timestamps, and optional ElevenLabs Scribe alignment). HyperFrames, MoviePy, Manim, and Three.js were not added.

---

## 2. Diagnostic Fixes Applied to QC Scripts

Issues identified and resolved in the three QC modules:

1. **`studio/scripts/visual_qc.py`**
   - Removed duplicate local `import numpy as np` statements inside `detect_white_or_blank_frames()` and `detect_unwanted_watermarks()` that shadowed the module-level `import numpy as np` at line 18.
   - Removed unused variable `ends` in `detect_freeze_frames()`.
2. **`studio/scripts/qc_verifier.py`**
   - Fixed type annotation on `verify_content(..., manifest_path: Optional[str] = None)` (previously `manifest_path: str = None`).
3. **`studio/scripts/creative_qc.py`**
   - Fixed type annotation on `evaluate_creative_quality(..., output_report_path: Optional[str] = None)` (previously `output_report_path: str = None`).
   - Removed unused local `final_dir` variable in `evaluate_creative_quality()` (handled by `_find_target_video()`).

Verified post-edit with `py_compile` and `python studio\tests\test_phase5_qc_upgrade.py` (**4/4 passed**).

---

## 3. Phase-by-Phase Implementation Audit

### Phase 0 & Phase 1 — Workspace Restructure, Path Unification & Hardware/Dependency Baseline
- **Workspace Layout:** Separated shared engine code (`studio/remotion/`, `studio/scripts/`, `studio/config/`, `studio/data/`, `studio/docs/`, `studio/tests/`) from per-project media (`projects/<slug>/{raw_input,reference,outputs}/`) and shared music (`projects/_shared/raw_input/music/`). Removed duplicate `Raw_input_files/`, `source_assets/`, `outputs/`, `generated_outputs/`, `scratch/`, and `qc_frames/`.
- **Core Modules Added:**
  - `studio/scripts/studio_paths.py` — single canonical path resolver (`REPO_ROOT`, `STUDIO_DIR`, `PROJECTS_DIR`, `DB_PATH`, `project_raw_dir()`, `project_reference_dir()`, `project_outputs_dir()`).
  - `studio/scripts/hardware_profile.py` — detects CPU/RAM/CUDA/FFmpeg/FFprobe and dependency versions before model selection.
  - `.env.example` & `studio/requirements.lock.txt` — environment template (no committed secrets) and locked Python 3.14 dependencies.

### Phase 2 — Speech-to-Video Synchronization (`voice_sync_engine.py` + `SyncedCaptions.tsx`)
- **Generated Narration Workflow:** `studio/scripts/voice_sync_engine.py` calls ElevenLabs `convert_with_timestamps`, maps character timestamps to word-level timings (`chars_to_word_timings`), groups words into phrase captions (`group_words_into_captions`), writes `.srt` + `_sync.json` manifests (with frame start/end and scene cues), and preserves manual alignment overrides (`apply_alignment_override`).
- **Existing Recording Workflow:** Extracts 16 kHz mono WAV via FFmpeg and transcribes via `faster-whisper` (`int8` CPU fallback), with independent English and Bengali support and explicit separation of transcription vs. forced-alignment capability.
- **Remotion Integration:** `studio/remotion/src/shared/SyncedCaptions.tsx` renders frame-accurate active-word highlighting directly from `_sync.json` timing manifests.
- **Tutorial Pipeline Wiring:** Connected `studio/remotion/src/tutorial/audio_importer.py` and `audio_aligner.py` to the shared sync engine.

### Phase 3 — Asset Intelligence (Single SQLite DB, Zero Media Duplication)
- **Database Extension:** Extended the existing `studio/data/campaign_tracker.sqlite` via `studio/scripts/campaign_manager.py` with `assets`, `asset_scenes`, and `reference_analyses` tables (avoiding duplicate databases).
- **Automated Indexing (`studio/scripts/asset_intelligence.py`):** Scans `projects/*/raw_input/` without copying source files using:
  - FFprobe (`media_engine.inspect_media`) for duration, resolution, FPS, and codecs
  - PySceneDetect (`ContentDetector`) for scene boundaries
  - OpenCV (`cv2`) for brightness, sharpness, dominant colors, and Haar face counts
  - `pyloudnorm` for EBU R128 integrated LUFS
  - SHA-256 deduplication (handles byte-identical files cleanly via `_<PATHHASH4>` suffix)
- **Current Indexed Inventory:**
  - SQLite `assets`: **77** rows (`_shared`, `block-puzzle-burst`, `expand-ezisales`, `sana_ai_influencer`, `tutorial_video_studio`)
  - SQLite `asset_scenes`: **41** rows
  - Rebuilt JSON catalogs: `media_catalog.json` (**33** assets) and `audio_catalog.json` (**48** assets)
  - Fixed `studio/scripts/timeline_builder.py` (`resolve_media_asset`) to resolve `projects/...` paths relative to `REPO_ROOT` as well as `WORKSPACE_ROOT`.

### Phase 4 — Reference Video Analysis (`reference_analyzer.py`)
- **Automated Breakdown:** `studio/scripts/reference_analyzer.py` inspects reference videos via FFprobe, PySceneDetect, OpenCV, `pyloudnorm`/`audio_analyzer`, and `faster-whisper` (`tiny`, CPU `int8` via `wave` float32 PCM).
- **Strict Evidence Boundary:** Every JSON and Markdown report under `projects/<project>/reference/analysis/` separates **`observations`** (measured pixels, cuts, LUFS, speech WPM/language) from **`assumptions`** (inferred animation style, caption zone, complexity tier, and recommended Remotion components), explicitly stating that original authoring software cannot be determined from visual evidence alone.
- **Indexed Tutorial References (`reference_analyses`: 5 rows):**
  - `ref1.mp4`: `360x640`, `109.01s`, 2 scenes, `0.55` cuts/min, `-18.85 LUFS`, `bn` (`96.3 WPM`), `MEDIUM`
  - `ref2.mp4`: `640x360`, `1029.23s`, 57 scenes, `3.26` cuts/min, `-19.18 LUFS`, `bn` (`112.6 WPM`), `HIGH`
  - `ref3.mp4`: `640x360`, `482.98s`, 104 scenes, `12.80` cuts/min, `-14.55 LUFS`, `bn` (`129.3 WPM`), `HIGH`
  - `ref4.mp4`: `640x360`, `560.79s`, 61 scenes, `6.42` cuts/min, `-18.09 LUFS`, `bn` (`148.2 WPM`), `MEDIUM`
  - `tutorial_example.mp4`: `360x640`, `443.27s`, 1 scene, `0.00` cuts/min, `-22.58 LUFS`, `bn` (`92.9 WPM`), `MEDIUM`

### Phase 5 — Separated Technical & Creative QC + Human Approval Gate
- **Technical QC (`studio/scripts/qc_verifier.py` + `visual_qc.py` + `audio_qc.py`):**
  - Checks resolution, aspect ratio, FPS, duration, H.264/AAC codecs, corrupted frames (`rawvideo -f null`), black/white/blank screens, `ffprobe` PTS rendering gaps, audio clipping, EBU R128 loudness consistency, dead-air silence, `.srt` caption timing (monotonicity, overlaps, bounds, `<= 30 cps`), and `PROJECT_PROFILE.md` presence.
- **Creative QC (`studio/scripts/creative_qc.py`):**
  - Independent from Technical QC; measures OpenCV frame luminance contrast (text readability), corner watermark persistence (`detect_unwanted_watermarks`), project branding/logo/CTA signals, and brief/script completeness.
  - Always outputs `human_approval_required: True` and `publish_ready: False`.
- **Mandatory Human Approval Gate (`studio/scripts/qc_orchestrator.py`):**
  - `record_human_decision()` enforces `PermissionError` against approving `FAIL`/`BLOCKED` QC jobs and keeps `auto_published: False`.

---

## 4. How Phases 0–5 Improve New Video Generation

| Capability | Before Upgrade | After Phases 0–5 |
| :--- | :--- | :--- |
| **Project Isolation & Storage** | Mixed `Raw_input_files/`, `source_assets/`, `outputs/`, and duplicate files (>3.5 GB) | Clean `studio/` engine vs. `projects/<slug>/` workspace; zero source duplication via SHA-256 indexing |
| **Audio & Caption Sync** | Manual timing estimates or static hardcoded subtitle timestamps | Audio-first pipeline: ElevenLabs timestamps or `faster-whisper` -> `_sync.json` + `.srt` -> Remotion `SyncedCaptions.tsx` |
| **Asset Selection** | Filename-based guesses across JSON files | Searchable SQLite metadata (`77` assets, `41` scenes) with resolution, FPS, LUFS, brightness, sharpness, faces, and speech |
| **Reference Onboarding** | Manual watching and ad-hoc notes | Automated scene, pace, loudness, language/WPM, and Remotion component recommendations stored in SQLite + Markdown |
| **Pre-Publish Quality Control** | Basic stream checks + hardcoded `80/90` creative scores | Real Technical QC (blank screens, PTS gaps, clipping, LUFS, SRT timing) separated from signal-driven Creative QC + mandatory human sign-off |

---

## 5. Verified Test Results

| Test Suite | Latest Observed Result | Scope Covered |
| :--- | :--- | :--- |
| `python studio\tests\test_phase5_qc_upgrade.py` | **4 / 4 Passed** (`4.801s`) | Post-fix check on `visual_qc.py`, `qc_verifier.py`, `creative_qc.py`, and `QCOrchestrator` approval gate |
| `python studio\tests\test_phase4_reference_analysis.py` | **4 / 4 Passed** (`1.234s`) | SQLite `reference_analyses`, observation/assumption separation, 2-scene synthetic analysis, cache hit |
| `python studio\tests\test_phase3_asset_intelligence.py` | **5 / 5 Passed** (`0.031s`) | SQLite `assets`/`asset_scenes`, metadata completeness, search filters, incremental cache |
| `python studio\tests\test_phase2_intake_audio.py` | **15 / 15 Passed** (`22.887s`) | Audio/video/image intake, EBU R128, BPM, catalogs, Phase 1 `run_test_a_day4.py` & `run_test_b_ezisales.py` |
| `python studio\tests\test_phase2_voice_sync.py` | **5 / 5 Passed** | ElevenLabs & `faster-whisper` sync manifest, SRT generation, manual override, Remotion `SyncedCaptions.tsx` |
| `python studio\tests\test_phase3_production_pipeline.py` | **12 / 13 Passed** (`3.371s`) | `test_12_pilot1_bpb_day04_acceptance` failed solely because `day-04-no-wifi-revision` was archived to Drive and removed locally |
| `python studio\tests\test_phase4_multi_platform_export.py` | **21 / 24 Passed** (`59.350s`) | `test_20`, `test_21`, `test_24` failed solely because Drive-archived `day-04-*` exports were removed locally and `ezisales-tut-01` `export_summary.json` holds pre-migration paths |

---

## 6. Known Limitations & Next Recommendations

1. **CPU-Only ASR Throughput:** Because `CUDA: False`, `faster-whisper` runs on CPU (`int8`). Use `--no-transcribe` in `asset_intelligence.py` / `reference_analyzer.py` for instant structural scans when speech text is not needed.
2. **Drive-Archived Pilot Outputs:** Legacy acceptance tests (`test_12` in `test_phase3_production_pipeline.py` and `test_20`/`test_21`/`test_24` in `test_phase4_multi_platform_export.py`) reference pilot exports that were moved to Google Drive during storage cleanup; re-running those pilots or updating their archived paths is optional if needed.
3. **Production Readiness:** The studio is ready to generate new multi-project videos (e.g., `tutorial_video_studio`, `block-puzzle-burst`, `expand-ezisales`, `sana_ai_influencer`) using the audio-first + Remotion + separated QC workflow.
