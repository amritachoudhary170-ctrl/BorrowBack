"""Notification service placeholder for BorrowBack.

Future responsibility:
    Create and retrieve user notifications for borrow events and return reminders.
"""


def create_notification(user_id, message, category="info"):
    """Create a notification for a user.

    TODO: Insert notification record into SQLite.
    """
    raise NotImplementedError("Notification creation service is not implemented yet.")


def mark_as_read(notification_id, user_id):
    """Mark a notification as read.

    TODO: Update is_read flag for notification owned by user_id.
    """
    raise NotImplementedError("Notification read-state service is not implemented yet.")
