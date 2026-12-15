"""Notification model placeholder for BorrowBack.

Future responsibility:
    Represent user notifications for borrow approvals, reminders, and returns.
"""


class Notification:
    """Placeholder Notification entity (no database table created yet).

    TODO:
        - Define SQL/SQLite schema with user_id, message, category, is_read, and created_at.
    """

    def __init__(self, id=None, user_id=None, message=None, is_read=False):
        """Initialize a placeholder Notification object."""
        self.id = id
        self.user_id = user_id
        self.message = message
        self.is_read = is_read

    @classmethod
    def list_for_user(cls, user_id):
        """Fetch notifications for a given user.

        TODO: Query notifications table filtered by user_id.
        """
        raise NotImplementedError("Notification lookup is not implemented yet.")
