"""Notification service for creating and reading user notifications."""

from datetime import date, timedelta

from ..extensions import db
from ..models import BorrowRequest, Item, Notification


def create_notification(user_id, notification_type, message):
    """Create and persist a notification for a user."""
    notif = Notification(
        user_id=user_id,
        notification_type=notification_type,
        message=message,
    )
    db.session.add(notif)
    return notif


def mark_notification_read(notification_id, user_id):
    """Mark a notification as read if owned by user_id. Returns (notif, error)."""
    notif = Notification.query.get(notification_id)
    if notif is None:
        return None, "Notification not found."
    if notif.user_id != user_id:
        return None, "You are not authorized to update this notification."
    notif.is_read = True
    db.session.commit()
    return notif, None


def get_due_and_overdue_reminders(user_id):
    """Return dynamic due-soon and overdue reminders for a user's active borrowings."""
    today = date.today()
    soon = today + timedelta(days=2)

    active = (
        BorrowRequest.query.join(Item)
        .filter(
            BorrowRequest.borrower_id == user_id,
            BorrowRequest.status.in_(["approved", "borrowed", "overdue"]),
            BorrowRequest.due_date.isnot(None),
        )
        .all()
    )

    reminders = []
    for req in active:
        if req.due_date < today or req.status == "overdue":
            reminders.append(
                {
                    "type": "overdue",
                    "item_name": req.item.name,
                    "due_date": req.due_date,
                    "request_id": req.id,
                    "message": f"'{req.item.name}' was due on {req.due_date.isoformat()} and is overdue!",
                }
            )
        elif req.due_date <= soon:
            reminders.append(
                {
                    "type": "due_soon",
                    "item_name": req.item.name,
                    "due_date": req.due_date,
                    "request_id": req.id,
                    "message": f"'{req.item.name}' is due on {req.due_date.isoformat()}.",
                }
            )
    return reminders
