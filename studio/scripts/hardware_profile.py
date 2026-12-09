"""
hardware_profile.py — Studio Hardware Capability & Dependency Profiler.

Detects CPU cores, RAM, NVIDIA/CUDA availability, bundled FFmpeg/FFprobe paths,
and installed AI video/audio packages to select safe runtime defaults (CPU int8
fallback vs GPU).
"""

import argparse
import importlib
import json
import os
import platform
import shutil
import subprocess
import sys
from typing import Any, Dict, List

import psutil

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from media_engine import get_ffmpeg_cmd, get_ffprobe_cmd
from studio_paths import load_studio_env


def _probe_cuda() -> Dict[str, Any]:
    cuda_info: Dict[str, Any] = {
        "nvidia_smi_available": False,
        "ctranslate2_cuda_devices": 0,
        "cuda_available": False,
        "gpu_name": None,
    }
    if shutil.which("nvidia-smi"):
        try:
            res = subprocess.run(
                ["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader"],
                capture_output=True,
                text=True,
                timeout=5,
            )
            if res.returncode == 0 and res.stdout.strip():
                cuda_info["nvidia_smi_available"] = True
                cuda_info["gpu_name"] = res.stdout.strip().splitlines()[0]
        except Exception:
            pass

    try:
        import ctranslate2

        count = int(ctranslate2.get_cuda_device_count())
        cuda_info["ctranslate2_cuda_devices"] = count
        if count > 0:
            cuda_info["cuda_available"] = True
    except Exception:
        pass

    return cuda_info


def _check_packages(names: List[str]) -> Dict[str, Any]:
    results: Dict[str, Any] = {}
    for mod_name in names:
        try:
            mod = importlib.import_module(mod_name)
            results[mod_name] = {
                "installed": True,
                "version": getattr(mod, "__version__", "installed"),
            }
        except Exception as exc:
            results[mod_name] = {
                "installed": False,
                "error": str(exc),
            }
    return results


def get_hardware_profile() -> Dict[str, Any]:
    """Return full studio hardware, binary, API key presence, and model defaults."""
    load_studio_env()
    mem = psutil.virtual_memory()
    cuda = _probe_cuda()

    ffmpeg_cmd = get_ffmpeg_cmd()
    ffprobe_cmd = get_ffprobe_cmd()
    ffmpeg_ok = bool(ffmpeg_cmd and (shutil.which(ffmpeg_cmd[0]) or os.path.exists(ffmpeg_cmd[0])))
    ffprobe_ok = bool(ffprobe_cmd and (shutil.which(ffprobe_cmd[0]) or os.path.exists(ffprobe_cmd[0])))

    packages = _check_packages(
        [
            "faster_whisper",
            "ctranslate2",
            "elevenlabs",
            "pyloudnorm",
            "scipy",
            "cv2",
            "scenedetect",
            "dotenv",
            "numpy",
            "PIL",
            "whisperx",
        ]
    )

    if cuda["cuda_available"]:
        recommended_asr = {
            "device": "cuda",
            "compute_type": "float16",
            "default_whisper_model_en": "medium",
            "default_whisper_model_bn": "large-v3",
            "cpu_threads": os.cpu_count() or 4,
        }
    else:
        recommended_asr = {
            "device": "cpu",
            "compute_type": "int8",
            "default_whisper_model_en": "small",
            "default_whisper_model_bn": "medium",
            "cpu_threads": max(2, min(8, os.cpu_count() or 4)),
        }

    return {
        "os": platform.platform(),
        "python_version": platform.python_version(),
        "cpu_physical_cores": psutil.cpu_count(logical=False),
        "cpu_logical_threads": psutil.cpu_count(logical=True),
        "ram_total_gb": round(mem.total / (1024 ** 3), 2),
        "ram_available_gb": round(mem.available / (1024 ** 3), 2),
        "cuda": cuda,
        "recommended_asr_config": recommended_asr,
        "binaries": {
            "ffmpeg": {"cmd": ffmpeg_cmd, "available": ffmpeg_ok},
            "ffprobe": {"cmd": ffprobe_cmd, "available": ffprobe_ok},
        },
        "env_keys_configured": {
            "ELEVENLABS_API_KEY": bool(os.environ.get("ELEVENLABS_API_KEY", "").strip()),
            "OPENAI_API_KEY": bool(os.environ.get("OPENAI_API_KEY", "").strip()),
            "GEMINI_API_KEY": bool(os.environ.get("GEMINI_API_KEY", "").strip()),
            "HF_TOKEN": bool(os.environ.get("HF_TOKEN", "").strip()),
        },
        "packages": packages,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Inspect studio hardware and AI dependency readiness")
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON")
    args = parser.parse_args()

    profile = get_hardware_profile()
    if args.json:
        print(json.dumps(profile, indent=2))
        return

    print("=== STUDIO HARDWARE & AI PROFILE ===")
    print(f"OS:       {profile['os']}")
    print(f"Python:   {profile['python_version']}")
    print(f"CPU:      {profile['cpu_physical_cores']} cores / {profile['cpu_logical_threads']} threads")
    print(f"RAM:      {profile['ram_available_gb']} GB free / {profile['ram_total_gb']} GB total")
    print(f"CUDA:     {profile['cuda']['cuda_available']} ({profile['cuda']['gpu_name'] or 'CPU fallback'})")
    print(f"ASR Mode: {profile['recommended_asr_config']}")
    print(f"FFmpeg:   {profile['binaries']['ffmpeg']}")
    print(f"FFprobe:  {profile['binaries']['ffprobe']}")
    print("Packages:")
    for name, info in profile["packages"].items():
        status = info["version"] if info["installed"] else "NOT INSTALLED"
        print(f"  - {name}: {status}")


if __name__ == "__main__":
    main()
