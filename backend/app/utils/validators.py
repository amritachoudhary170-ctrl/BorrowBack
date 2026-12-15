"""Input and file upload validation helpers for BorrowBack."""

from flask import current_app


def allowed_file(filename: str) -> bool:
    """Return True if filename has an allowed image extension."""
    if not filename or "." not in filename:
        return False
    ext = filename.rsplit(".", 1)[1].lower()
    allowed = current_app.config.get(
        "ALLOWED_EXTENSIONS", {"png", "jpg", "jpeg", "gif", "webp"}
    )
    return ext in allowed


def validate_registration(name, email, college_id, password, confirm_password=None):
    """Validate registration form fields. Returns a list of error strings."""
    errors = []
    if not name or not name.strip():
        errors.append("Full name is required.")
    if not email or "@" not in email or "." not in email.split("@")[-1]:
        errors.append("A valid email address is required.")
    if not college_id or not college_id.strip():
        errors.append("College ID is required.")
    if not password or len(password) < 6:
        errors.append("Password must be at least 6 characters long.")
    if confirm_password is not None and password != confirm_password:
        errors.append("Passwords do not match.")
    return errors


def validate_item_form(name, category):
    """Validate item creation/editing fields. Returns a list of error strings."""
    errors = []
    if not name or not name.strip():
        errors.append("Item name is required.")
    if not category or not category.strip():
        errors.append("Category is required.")
    return errors


def validate_rating(rating_raw):
    """Parse and validate a 1-5 integer rating. Returns (rating_int, error_or_none)."""
    try:
        rating = int(rating_raw)
    except (TypeError, ValueError):
        return None, "Rating must be a number between 1 and 5."
    if rating < 1 or rating > 5:
        return None, "Rating must be between 1 and 5."
    return rating, None
