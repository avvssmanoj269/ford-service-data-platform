import os
from pathlib import Path

import yaml
from dotenv import load_dotenv


def load_env() -> None:
    load_dotenv()


def get_env_value(key: str, default: str | None = None) -> str | None:
    load_env()
    return os.getenv(key, default)


def load_yaml_config(config_path: str | Path) -> dict:
    with open(config_path, "r", encoding="utf-8") as file:
        return yaml.safe_load(file)
    