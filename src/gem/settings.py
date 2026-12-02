import os
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = Path(os.environ.get("GEM_DATA_DIR", REPO_ROOT / "data"))
RAW_DIR = DATA_DIR / "raw"
