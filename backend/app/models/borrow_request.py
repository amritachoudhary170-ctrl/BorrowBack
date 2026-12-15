"""Borrow request table model; no workflow behavior is implemented."""

from datetime import datetime, timezone

from sqlalchemy import CheckConstraint, Index

from ..extensions import db


def _utc_now():
    return datetime.now(timezone.utc)


class BorrowRequest(db.Model):
    __tablename__ = "borrow_requests"
    __table_args__ = (
        CheckConstraint(
            "status IN ('pending', 'approved', 'borrowed', 'returned', "
            "'rejected', 'cancelled', 'overdue')",
            name="ck_borrow_requests_status",
        ),
        CheckConstraint("requested_days > 0", name="ck_borrow_requests_requested_days"),
        CheckConstraint(
            "borrow_date IS NULL OR due_date IS NULL OR due_date >= borrow_date",
            name="ck_borrow_requests_dates",
        ),
        Index("ix_borrow_requests_item_status", "item_id", "status"),
        Index("ix_borrow_requests_borrower_status", "borrower_id", "status"),
    )

    id = db.Column(db.Integer, primary_key=True)
    item_id = db.Column(
        db.Integer, db.ForeignKey("items.id", ondelete="RESTRICT"), nullable=False, index=True
    )
    borrower_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="RESTRICT"), nullable=False, index=True
    )
    # Supported values: pending, approved, borrowed, returned, rejected,
    # cancelled, overdue. These are storage values only, not a workflow.
    status = db.Column(
        db.String(20), nullable=False, default="pending", server_default="pending"
    )
    requested_days = db.Column(db.Integer, nullable=False, default=1, server_default="1")
    borrow_date = db.Column(db.Date, nullable=True)
    due_date = db.Column(db.Date, nullable=True)
    return_date = db.Column(db.Date, nullable=True)
    condition_before = db.Column(db.Text, nullable=True)
    condition_after = db.Column(db.Text, nullable=True)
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

    item = db.relationship("Item", back_populates="borrow_requests")
    borrower = db.relationship("User", back_populates="borrow_requests")
    reviews = db.relationship("Review", back_populates="request")
