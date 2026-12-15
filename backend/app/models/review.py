"""Review table model; no review submission behavior is implemented."""

from datetime import datetime, timezone

from sqlalchemy import CheckConstraint, UniqueConstraint

from ..extensions import db


def _utc_now():
    return datetime.now(timezone.utc)


class Review(db.Model):
    __tablename__ = "reviews"
    __table_args__ = (
        CheckConstraint("rating >= 1 AND rating <= 5", name="ck_reviews_rating_range"),
        UniqueConstraint(
            "request_id", "reviewer_id", name="uq_reviews_request_reviewer"
        ),
    )

    id = db.Column(db.Integer, primary_key=True)
    request_id = db.Column(
        db.Integer,
        db.ForeignKey("borrow_requests.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    reviewer_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="RESTRICT"), nullable=False, index=True
    )
    reviewee_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="RESTRICT"), nullable=False, index=True
    )
    rating = db.Column(db.SmallInteger, nullable=False)
    comment = db.Column(db.Text, nullable=True)
    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=_utc_now,
        server_default=db.func.now(),
    )

    request = db.relationship("BorrowRequest", back_populates="reviews")
    reviewer = db.relationship(
        "User", foreign_keys=[reviewer_id], back_populates="reviews_written"
    )
    reviewee = db.relationship(
        "User", foreign_keys=[reviewee_id], back_populates="reviews_received"
    )
