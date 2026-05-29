from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = BASE_DIR / "data"
CONFIG_DIR = BASE_DIR / "configs"
SRC_DIR = BASE_DIR / "src"

SAMPLE_DATA_DIR = DATA_DIR / "sample" / "team_a"