"""Notifications routes placeholder for BorrowBack.

Future responsibility:
    Handle viewing notifications and marking notifications as read
    for notifications.html.
"""


def list_notifications_route():
    """Handle GET /notifications.

    TODO: Fetch user notifications via notification_service and render notifications.html.
    """
    raise NotImplementedError("Notifications route is not implemented yet.")


def mark_notification_read_route(notification_id):
    """Handle POST /notifications/<notification_id>/read.

    TODO: Mark notification as read for the active session user.
    """
    raise NotImplementedError("Mark notification read route is not implemented yet.")
