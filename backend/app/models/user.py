"""User table model; authentication behavior is intentionally not included."""

from datetime import datetime, timezone

from sqlalchemy import CheckConstraint, Index, UniqueConstraint, text

from ..extensions import db


def _utc_now():
    return datetime.now(timezone.utc)


class User(db.Model):
    __tablename__ = "users"
    __table_args__ = (
        UniqueConstraint("email", name="uq_users_email"),
        UniqueConstraint("college_id", name="uq_users_college_id"),
        CheckConstraint(
            "verification_status IN ('unverified', 'pending', 'verified', 'rejected')",
            name="ck_users_verification_status",
        ),
        CheckConstraint("trust_score >= 0 AND trust_score <= 5", name="ck_users_trust_score"),
        Index("ix_users_name", "name"),
    )

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(254), nullable=False)
    college_id = db.Column(db.String(80), nullable=False)
    # Deliberately nullable: this schema does not implement authentication.
    password_hash = db.Column(db.String(255), nullable=True)
    campus = db.Column(db.String(120), nullable=True)
    verification_status = db.Column(
        db.String(20), nullable=False, default="unverified", server_default="unverified"
    )
    trust_score = db.Column(
        db.Numeric(3, 2), nullable=False, default=0, server_default=text("0")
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

    items = db.relationship("Item", back_populates="owner")
    borrow_requests = db.relationship("BorrowRequest", back_populates="borrower")
    reviews_written = db.relationship(
        "Review", foreign_keys="Review.reviewer_id", back_populates="reviewer"
    )
    reviews_received = db.relationship(
        "Review", foreign_keys="Review.reviewee_id", back_populates="reviewee"
    )
    notifications = db.relationship("Notification", back_populates="user")
