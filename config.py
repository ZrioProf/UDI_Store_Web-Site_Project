from pathlib import Path


class Config:
    BASE_DIR = Path(__file__).resolve().parent

    INSTANCE_DIR = BASE_DIR / "instance"
    INSTANCE_DIR.mkdir(parents=True, exist_ok=True)

    UPLOAD_FOLDER = BASE_DIR / "static" / "uploads"
    UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)

    SECRET_KEY = "dev-secret-key-change-me"

    SQLALCHEMY_DATABASE_URI = "sqlite:///" + str(INSTANCE_DIR / "app.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    MAX_CONTENT_LENGTH = 5 * 1024 * 1024
