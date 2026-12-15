"""Authentication service for user registration and login."""

from werkzeug.security import check_password_hash, generate_password_hash

from ..extensions import db
from ..models import User


def register_user(name, email, college_id, password, campus=None):
    """Create a new user with a hashed password.

    Returns (user, error_message).
    """
    normalized_email = email.strip().lower()
    normalized_college_id = college_id.strip()

    if User.query.filter_by(email=normalized_email).first() is not None:
        return None, "An account with this email already exists."

    if User.query.filter_by(college_id=normalized_college_id).first() is not None:
        return None, "An account with this College ID already exists."

    user = User(
        name=name.strip(),
        email=normalized_email,
        college_id=normalized_college_id,
        password_hash=generate_password_hash(password),
        campus=campus.strip() if campus and campus.strip() else None,
        verification_status="verified",
    )
    db.session.add(user)
    db.session.commit()
    return user, None


def authenticate_user(email, password):
    """Verify user credentials. Returns User if valid, else None."""
    if not email or not password:
        return None
    user = User.query.filter_by(email=email.strip().lower()).first()
    if user is None or not user.password_hash:
        return None
    if not check_password_hash(user.password_hash, password):
        return None
    return user
