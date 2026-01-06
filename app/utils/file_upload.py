import os
import uuid
from fastapi import UploadFile
from pathlib import Path

# BASE DIRECTORY = app/
BASE_DIR = Path(__file__).resolve().parent.parent

# app/uploads
BASE_UPLOAD_DIR = BASE_DIR / "uploads"

def save_image(file: UploadFile, folder: str) -> str:
    upload_dir = BASE_UPLOAD_DIR / folder
    upload_dir.mkdir(parents=True, exist_ok=True)

    ext = file.filename.split(".")[-1]
    filename = f"{uuid.uuid4()}.{ext}"

    file_path = upload_dir / filename

    with open(file_path, "wb") as f:
        f.write(file.file.read())

    # IMPORTANT: return relative path for DB
    return f"uploads/{folder}/{filename}"



def delete_image(path: str | None):
    if path and os.path.exists(path):
        os.remove(path)