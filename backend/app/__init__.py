"""Flask application factory for the BorrowBack database foundation."""

from pathlib import Path

from dotenv import load_dotenv
from flask import Flask

BACKEND_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(BACKEND_ROOT / ".env")

from .config import Config
from .extensions import init_extensions


def create_app(config_object=None):
    """Create the database-only Flask application.

    The instance path is the backend project root so the required relative URI
    ``sqlite:///instance/borrowback.db`` resolves to ``backend/instance``.
    No routes are registered and tables are created only by explicit scripts.
    """
    (BACKEND_ROOT / "instance").mkdir(parents=True, exist_ok=True)

    app = Flask(__name__, instance_path=str(BACKEND_ROOT), static_folder=None)
    app.config.from_object(Config)
    if config_object is not None:
        if isinstance(config_object, dict):
            app.config.update(config_object)
        else:
            app.config.from_object(config_object)

    init_extensions(app)

    # Import models so Flask-Migrate can discover their metadata.
    from . import models

    return app
