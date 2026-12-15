"""Configuration for the local BorrowBack database foundation."""

import os


class Config:
    """Default local configuration; database URLs can be overridden in .env."""

    DATABASE_URL = os.getenv(
        "DATABASE_URL", "sqlite:///instance/borrowback.db"
    )
    SQLALCHEMY_DATABASE_URI = DATABASE_URL
    SQLALCHEMY_TRACK_MODIFICATIONS = False


class TestingConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite://"
