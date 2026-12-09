"""
studio_paths.py — Canonical Path & Environment Resolver for the Studio.

Single source of truth for resolving paths across the reorganized layout:
  REPO_ROOT/
  ├── studio/
  │   ├── remotion/
  │   ├── scripts/
  │   ├── config/
  │   ├── data/
  │   ├── templates/
  │   ├── docs/
  │   └── tests/
  └── projects/
      └── <project_slug>/
          ├── raw_input/
          ├── reference/
          └── outputs/
"""

import os
from typing import Optional

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
STUDIO_DIR = os.path.dirname(SCRIPTS_DIR)
REPO_ROOT = os.path.dirname(STUDIO_DIR)

REMOTION_DIR = os.path.join(STUDIO_DIR, "remotion")
CONFIG_DIR = os.path.join(STUDIO_DIR, "config")
DATA_DIR = os.path.join(STUDIO_DIR, "data")
TEMPLATES_DIR = os.path.join(STUDIO_DIR, "templates")
DOCS_DIR = os.path.join(STUDIO_DIR, "docs")
TESTS_DIR = os.path.join(STUDIO_DIR, "tests")
PROJECTS_DIR = os.path.join(REPO_ROOT, "projects")
DB_PATH = os.path.join(DATA_DIR, "campaign_tracker.sqlite")


def project_dir(slug: str) -> str:
    """Return the root directory for a project slug."""
    return os.path.join(PROJECTS_DIR, slug)


def project_raw_dir(slug: str) -> str:
    """Return the canonical raw_input directory for a project slug."""
    return os.path.join(PROJECTS_DIR, slug, "raw_input")


def project_reference_dir(slug: str) -> str:
    """Return the reference directory for a project slug."""
    return os.path.join(PROJECTS_DIR, slug, "reference")


def project_outputs_dir(slug: str) -> str:
    """Return the outputs directory for a project slug."""
    return os.path.join(PROJECTS_DIR, slug, "outputs")


def shared_music_dir() -> str:
    """Return the shared music directory under projects/_shared/raw_input/music."""
    return os.path.join(PROJECTS_DIR, "_shared", "raw_input", "music")


def load_studio_env(env_path: Optional[str] = None) -> bool:
    """Load <REPO_ROOT>/.env without overwriting existing environment variables."""
    target = env_path or os.path.join(REPO_ROOT, ".env")
    if not os.path.exists(target):
        return False

    try:
        from dotenv import load_dotenv
        load_dotenv(target, override=False)
    except ImportError:
        with open(target, "r", encoding="utf-8") as fh:
            for raw_line in fh:
                line = raw_line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, val = line.split("=", 1)
                key = key.strip()
                val = val.strip().strip('"').strip("'")
                if key and key not in os.environ:
                    os.environ[key] = val

    # Support legacy lowercase alias `elevenlabs_api` in .env
    if not os.environ.get("ELEVENLABS_API_KEY") and os.environ.get("elevenlabs_api"):
        os.environ["ELEVENLABS_API_KEY"] = os.environ["elevenlabs_api"]
    return True
