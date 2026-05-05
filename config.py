from pathlib import Path


class Config:
    # Базовая папка проекта
    BASE_DIR = Path(__file__).resolve().parent

    # Секретный ключ нужен для сессий, форм и авторизации.
    # Для учебного проекта оставляем так, но в реальном проекте ключ хранят в .env.
    SECRET_KEY = "dev-secret-key-change-me"

    # База SQLite будет храниться в папке instance/app.db
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + str(BASE_DIR / "instance" / "app.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Настройки загрузки изображений товаров
    UPLOAD_FOLDER = BASE_DIR / "static" / "uploads"
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024
