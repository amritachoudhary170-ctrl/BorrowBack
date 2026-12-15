"""Borrowing workflow and trust score service."""

from datetime import date, timedelta
from decimal import Decimal

from ..extensions import db
from ..models import BorrowRequest, Review
from .notification_service import create_notification


def mark_overdue_requests():
    """Update approved/borrowed requests whose due_date has passed to overdue."""
    today = date.today()
    overdue_reqs = BorrowRequest.query.filter(
        BorrowRequest.status.in_(["approved", "borrowed"]),
        BorrowRequest.due_date.isnot(None),
        BorrowRequest.due_date < today,
    ).all()
    if overdue_reqs:
        for req in overdue_reqs:
            req.status = "overdue"
        db.session.commit()


def create_borrow_request(item, borrower, requested_days=1):
    """Create a pending borrow request. Returns (borrow_request, error)."""
    if item.owner_id == borrower.id:
        return None, "You cannot request your own item."

    if not item.is_available:
        return None, "This item is currently unavailable."

    try:
        days = int(requested_days)
    except (TypeError, ValueError):
        return None, "Requested days must be a valid positive number."
    if days < 1 or days > 90:
        return None, "Requested days must be between 1 and 90."

    existing_pending = BorrowRequest.query.filter_by(
        item_id=item.id, borrower_id=borrower.id, status="pending"
    ).first()
    if existing_pending is not None:
        return None, "You already have a pending request for this item."

    req = BorrowRequest(
        item_id=item.id,
        borrower_id=borrower.id,
        status="pending",
        requested_days=days,
        condition_before=item.condition,
    )
    db.session.add(req)
    create_notification(
        user_id=item.owner_id,
        notification_type="borrow_request",
        message=f"{borrower.name} requested to borrow '{item.name}' for {days} day(s).",
    )
    db.session.commit()
    return req, None


def approve_request(borrow_request, owner):
    """Approve a pending borrow request. Returns (borrow_request, error)."""
    item = borrow_request.item
    if item.owner_id != owner.id:
        return None, "Only the item owner can approve this request."

    if borrow_request.status != "pending":
        return None, "Only pending requests can be approved."

    conflicting = BorrowRequest.query.filter(
        BorrowRequest.item_id == item.id,
        BorrowRequest.id != borrow_request.id,
        BorrowRequest.status.in_(["approved", "borrowed", "overdue"]),
    ).first()
    if conflicting is not None or not item.is_available:
        return None, "This item already has an active approved borrowing."

    today = date.today()
    borrow_request.status = "approved"
    borrow_request.borrow_date = today
    borrow_request.due_date = today + timedelta(days=borrow_request.requested_days)
    borrow_request.condition_before = item.condition
    item.is_available = False

    create_notification(
        user_id=borrow_request.borrower_id,
        notification_type="request_approved",
        message=(
            f"Your request to borrow '{item.name}' was approved! "
            f"Due date: {borrow_request.due_date.isoformat()}."
        ),
    )
    db.session.commit()
    return borrow_request, None


def reject_request(borrow_request, owner):
    """Reject a pending borrow request. Returns (borrow_request, error)."""
    item = borrow_request.item
    if item.owner_id != owner.id:
        return None, "Only the item owner can reject this request."

    if borrow_request.status != "pending":
        return None, "Only pending requests can be rejected."

    borrow_request.status = "rejected"
    create_notification(
        user_id=borrow_request.borrower_id,
        notification_type="request_rejected",
        message=f"Your request to borrow '{item.name}' was declined by {owner.name}.",
    )
    db.session.commit()
    return borrow_request, None


def return_request(borrow_request, actor, condition_after=None):
    """Mark an approved/borrowed/overdue request as returned. Returns (borrow_request, error)."""
    item = borrow_request.item
    if actor.id not in (item.owner_id, borrow_request.borrower_id):
        return None, "You are not authorized to mark this item as returned."

    if borrow_request.status not in ("approved", "borrowed", "overdue"):
        return None, "Only active borrowings can be marked as returned."

    borrow_request.status = "returned"
    borrow_request.return_date = date.today()
    if condition_after and condition_after.strip():
        borrow_request.condition_after = condition_after.strip()
        item.condition = condition_after.strip()
    item.is_available = True

    other_user_id = (
        borrow_request.borrower_id if actor.id == item.owner_id else item.owner_id
    )
    create_notification(
        user_id=other_user_id,
        notification_type="item_returned",
        message=f"'{item.name}' has been marked as returned.",
    )
    db.session.commit()
    return borrow_request, None


def cancel_request(borrow_request, borrower):
    """Cancel a pending request by the borrower. Returns (borrow_request, error)."""
    if borrow_request.borrower_id != borrower.id:
        return None, "Only the requester can cancel this request."

    if borrow_request.status != "pending":
        return None, "Only pending requests can be cancelled."

    borrow_request.status = "cancelled"
    db.session.commit()
    return borrow_request, None


def recalculate_trust_score(user):
    """Recalculate and persist a user's trust_score from their received reviews."""
    reviews = Review.query.filter_by(reviewee_id=user.id).all()
    if not reviews:
        user.trust_score = Decimal("0.00")
    else:
        avg = sum(r.rating for r in reviews) / len(reviews)
        user.trust_score = Decimal(f"{avg:.2f}")
    db.session.commit()
    return user.trust_score
