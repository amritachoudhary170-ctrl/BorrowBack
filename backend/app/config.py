"""Configuration definitions for the BorrowBack backend scaffold.

Future responsibility:
    Centralize Flask configuration values such as secret key references,
    SQLite database URI, session settings, and upload folder constraints.
"""

import os


class Config:
    """Base configuration placeholder.

    TODO:
        - Load real values from environment variables via os.environ.get().
        - Configure SQLite database connection URI.
        - Configure Flask session cookie security flags.
        - Define ALLOWED_EXTENSIONS and MAX_CONTENT_LENGTH for file uploads.
    """

    SECRET_KEY = os.environ.get("SECRET_KEY", "CHANGE_ME_IN_ENV")
    DATABASE_URI = os.environ.get("DATABASE_URI", "sqlite:///borrowback_placeholder.db")
    UPLOAD_FOLDER = os.environ.get("UPLOAD_FOLDER", "uploads")
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5 MB placeholder limit
