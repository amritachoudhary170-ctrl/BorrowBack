"""Item service for listing, searching, creating, updating, and deleting items."""

import os
import uuid
from pathlib import Path

from flask import current_app
from sqlalchemy import or_
from werkzeug.utils import secure_filename

from ..extensions import db
from ..models import Item
from ..utils.validators import allowed_file


def save_item_image(file_storage):
    """Validate and save an uploaded item image. Returns (relative_filename, error)."""
    if not file_storage or not file_storage.filename:
        return None, None

    if not allowed_file(file_storage.filename):
        return None, "Invalid image format. Allowed: png, jpg, jpeg, gif, webp."

    content_type = (file_storage.content_type or "").lower()
    allowed_types = {"image/png", "image/jpeg", "image/gif", "image/webp"}
    if content_type and content_type not in allowed_types:
        return None, "The uploaded file must be a PNG, JPEG, GIF, or WEBP image."

    upload_dir = Path(current_app.config["UPLOAD_FOLDER"])
    upload_dir.mkdir(parents=True, exist_ok=True)

    safe_name = secure_filename(file_storage.filename)
    unique_name = f"{uuid.uuid4().hex[:12]}_{safe_name}"
    dest = upload_dir / unique_name
    file_storage.save(str(dest))
    if dest.stat().st_size == 0:
        dest.unlink(missing_ok=True)
        return None, "The uploaded image is empty."
    return unique_name, None


def search_items(q=None, category=None, condition=None, location=None, availability=None):
    """Query items with optional search and filter parameters."""
    query = Item.query

    if q and q.strip():
        term = f"%{q.strip()}%"
        query = query.filter(or_(Item.name.ilike(term), Item.description.ilike(term)))

    if category and category.strip() and category.strip().lower() != "all":
        query = query.filter(Item.category == category.strip())

    if condition and condition.strip() and condition.strip().lower() != "all":
        query = query.filter(Item.condition == condition.strip())

    if location and location.strip():
        query = query.filter(Item.location.ilike(f"%{location.strip()}%"))

    if availability == "available":
        query = query.filter(Item.is_available.is_(True))
    elif availability == "unavailable":
        query = query.filter(Item.is_available.is_(False))

    return query.order_by(Item.created_at.desc()).all()


def create_item(owner_id, name, category, description=None, condition=None, location=None, image_path=None):
    """Create and persist a new item."""
    item = Item(
        owner_id=owner_id,
        name=name.strip(),
        category=category.strip(),
        description=description.strip() if description and description.strip() else None,
        condition=condition.strip() if condition and condition.strip() else None,
        location=location.strip() if location and location.strip() else None,
        image_path=image_path,
        is_available=True,
    )
    db.session.add(item)
    db.session.commit()
    return item


def update_item(item, name, category, description=None, condition=None, location=None, is_available=True, image_path=None):
    """Update an existing item."""
    item.name = name.strip()
    item.category = category.strip()
    item.description = description.strip() if description and description.strip() else None
    item.condition = condition.strip() if condition and condition.strip() else None
    item.location = location.strip() if location and location.strip() else None
    item.is_available = bool(is_available)
    if image_path is not None:
        item.image_path = image_path
    db.session.commit()
    return item


def delete_item(item):
    """Delete an item if it has no active borrow requests. Returns (success, error)."""
    active = [r for r in item.borrow_requests if r.status in ("pending", "approved", "borrowed", "overdue")]
    if active:
        return False, "Cannot delete an item with active or pending borrow requests."
    if item.image_path:
        upload_dir = Path(current_app.config["UPLOAD_FOLDER"])
        img_file = upload_dir / item.image_path
        if img_file.exists():
            os.remove(img_file)
    db.session.delete(item)
    db.session.commit()
    return True, None
