"""Item table model."""

from datetime import datetime, timezone

from sqlalchemy import Index

from ..extensions import db


def _utc_now():
    return datetime.now(timezone.utc)


class Item(db.Model):
    __tablename__ = "items"
    __table_args__ = (
        Index("ix_items_category", "category"),
        Index("ix_items_condition", "condition"),
        Index("ix_items_location", "location"),
        Index("ix_items_is_available", "is_available"),
    )

    id = db.Column(db.Integer, primary_key=True)
    owner_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="RESTRICT"), nullable=False, index=True
    )
    name = db.Column(db.String(160), nullable=False, index=True)
    category = db.Column(db.String(80), nullable=False)
    description = db.Column(db.Text, nullable=True)
    condition = db.Column(db.String(80), nullable=True)
    location = db.Column(db.String(160), nullable=True)
    # Stores a future relative path only; upload handling is not implemented.
    image_path = db.Column(db.String(512), nullable=True)
    is_available = db.Column(
        db.Boolean, nullable=False, default=True, server_default=db.true()
    )
    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=_utc_now,
        server_default=db.func.now(),
    )
    updated_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=_utc_now,
        onupdate=_utc_now,
        server_default=db.func.now(),
    )

    owner = db.relationship("User", back_populates="items")
    borrow_requests = db.relationship("BorrowRequest", back_populates="item")
