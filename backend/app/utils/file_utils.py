import os
import uuid
from pathlib import Path
from fastapi import UploadFile
from app.config import settings


def ensure_directories() -> None:
    directories = [
        settings.STATIC_DIR,
        settings.UPLOAD_DIR,
        settings.RESULT_DIR,
    ]
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)


async def save_upload_file(file: UploadFile, upload_dir: str) -> str:
    ensure_directories()

    suffix = Path(file.filename or "").suffix or ".jpg"
    filename = f"temp_{uuid.uuid4().hex}{suffix}"
    file_path = Path(upload_dir) / filename

    content = await file.read()
    with open(file_path, "wb") as f:
        f.write(content)

    return filename


def get_file_url(filename: str, base_dir: str) -> str:
    normalized_base_dir = base_dir.replace("\\", "/").strip("/")
    if normalized_base_dir.startswith("static/"):
        normalized_base_dir = normalized_base_dir[len("static/"):]
    elif normalized_base_dir == "static":
        normalized_base_dir = ""

    if normalized_base_dir:
        return f"/static/{normalized_base_dir}/{filename}"

    return f"/static/{filename}"
