from pydantic import BaseModel
from typing import Optional
from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = BASE_DIR / "static"
UPLOAD_DIR = STATIC_DIR / "uploads"
RESULT_DIR = STATIC_DIR / "results"
DEFAULT_MODEL_PATH = BASE_DIR / "yolo11n.pt"
ENV_FILE = BASE_DIR / ".env"
PATH_CONFIG_KEYS = {"STATIC_DIR", "UPLOAD_DIR", "RESULT_DIR", "YOLO_MODEL_PATH"}


def resolve_path_value(key: str, value: str) -> str:
    path = Path(value)
    if path.is_absolute():
        return str(path)

    if key == "STATIC_DIR":
        return str((BASE_DIR / path).resolve())

    if key in {"UPLOAD_DIR", "RESULT_DIR"}:
        return str((BASE_DIR / path).resolve())

    if key == "YOLO_MODEL_PATH":
        return str((BASE_DIR / path).resolve())

    return value


class Settings(BaseModel):
    APP_NAME: str = "RSOD Detection Platform"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True

    HOST: str = "0.0.0.0"
    PORT: int = 8000

    STATIC_DIR: str = str(STATIC_DIR)
    UPLOAD_DIR: str = str(UPLOAD_DIR)
    RESULT_DIR: str = str(RESULT_DIR)

    YOLO_MODEL_PATH: str = str(DEFAULT_MODEL_PATH)
    CONFIDENCE_THRESHOLD: float = 0.5
    IOU_THRESHOLD: float = 0.45

    CORS_ORIGINS: list = ["http://localhost:5173", "http://localhost:3000"]


def get_settings() -> Settings:
    settings = Settings()

    env_file = ENV_FILE
    if env_file.exists():
        with open(env_file, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#"):
                    key, value = line.split("=", 1)
                    if hasattr(settings, key):
                        try:
                            if key in PATH_CONFIG_KEYS:
                                value = resolve_path_value(key, value)
                            setattr(settings, key, type(getattr(settings, key))(value))
                        except ValueError:
                            pass

    return settings


settings = get_settings()
