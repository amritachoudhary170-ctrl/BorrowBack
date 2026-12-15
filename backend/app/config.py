"""Configuration for the local BorrowBack Flask application."""

import os
from pathlib import Path

BACKEND_ROOT = Path(__file__).resolve().parents[1]


class Config:
    """Default local configuration; values can be overridden in .env."""

    ENVIRONMENT = os.getenv("FLASK_ENV", "development").lower()
    AUTO_CREATE_DB = os.getenv("AUTO_CREATE_DB", "1" if ENVIRONMENT == "development" else "0") == "1"
    SECRET_KEY = os.getenv("SECRET_KEY")
    if not SECRET_KEY and ENVIRONMENT in {"production", "prod"}:
        raise RuntimeError("SECRET_KEY must be configured in production.")
    SECRET_KEY = SECRET_KEY or "local-development-only-change-me"
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///instance/borrowback.db")
    SQLALCHEMY_DATABASE_URI = DATABASE_URL
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    UPLOAD_FOLDER = str(BACKEND_ROOT / "uploads")
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5 MB
    ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp"}

    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = os.getenv("SESSION_COOKIE_SECURE", "0") == "1"
    WTF_CSRF_ENABLED = os.getenv("WTF_CSRF_ENABLED", "1") == "1"


class TestingConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite://"
    WTF_CSRF_ENABLED = False
