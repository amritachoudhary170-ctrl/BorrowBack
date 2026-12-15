"""Flask application factory for BorrowBack."""

from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, render_template
from jinja2 import ChoiceLoader, FileSystemLoader

BACKEND_ROOT = Path(__file__).resolve().parents[1]
PROJECT_ROOT = BACKEND_ROOT.parent
FRONTEND_TEMPLATES = PROJECT_ROOT
FRONTEND_STATIC = PROJECT_ROOT / "frontend" / "static"

load_dotenv(BACKEND_ROOT / ".env")

from .config import Config
from .extensions import db, init_extensions


def create_app(config_object=None):
    """Create and configure the BorrowBack Flask application."""
    (BACKEND_ROOT / "instance").mkdir(parents=True, exist_ok=True)
    (BACKEND_ROOT / "uploads").mkdir(parents=True, exist_ok=True)

    app = Flask(
        __name__,
        instance_path=str(BACKEND_ROOT),
        template_folder=str(FRONTEND_TEMPLATES),
        static_folder=str(FRONTEND_STATIC),
    )
    # Team-authored root pages are primary; generated templates remain available
    # only as fallback error pages during the transition.
    app.jinja_loader = ChoiceLoader(
        [
            FileSystemLoader(str(FRONTEND_TEMPLATES)),
            FileSystemLoader(str(PROJECT_ROOT / "frontend" / "templates")),
        ]
    )
    app.config.from_object(Config)
    if config_object is not None:
        if isinstance(config_object, dict):
            app.config.update(config_object)
        else:
            app.config.from_object(config_object)

    init_extensions(app)

    # Import models so Flask-Migrate can discover their metadata.
    from . import models  # noqa: F401
    if app.config.get("AUTO_CREATE_DB"):
        with app.app_context():
            db.create_all()
    from .models import Notification
    from .utils.permissions import get_current_user

    @app.context_processor
    def inject_user():
        user = get_current_user()
        unread_count = 0
        if user is not None:
            unread_count = Notification.query.filter_by(
                user_id=user.id, is_read=False
            ).count()
        return {"current_user": user, "unread_count": unread_count}

    from .routes.auth import auth_bp
    from .routes.borrowing import borrowing_bp
    from .routes.items import items_bp
    from .routes.notifications import notifications_bp
    from .routes.reviews import reviews_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(items_bp)
    app.register_blueprint(borrowing_bp)
    app.register_blueprint(notifications_bp)
    app.register_blueprint(reviews_bp)

    @app.errorhandler(404)
    def not_found(_error):
        return render_template("404.html"), 404

    @app.errorhandler(500)
    def internal_error(_error):
        return render_template("500.html"), 500

    return app
