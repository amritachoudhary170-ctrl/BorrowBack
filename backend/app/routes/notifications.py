"""Notification routes."""

from flask import Blueprint, abort, flash, redirect, render_template, url_for

from ..models import Notification
from ..services.notification_service import (
    get_due_and_overdue_reminders,
    mark_notification_read,
)
from ..utils.permissions import get_current_user, login_required

notifications_bp = Blueprint("notifications", __name__)


@notifications_bp.route("/notifications")
@notifications_bp.route("/notifications.html")
@login_required
def notifications_list():
    user = get_current_user()
    notifications = (
        Notification.query.filter_by(user_id=user.id)
        .order_by(Notification.created_at.desc())
        .all()
    )
    reminders = get_due_and_overdue_reminders(user.id)
    return render_template(
        "notifications.html",
        notifications=notifications,
        reminders=reminders,
    )


@notifications_bp.route("/notifications/<int:notification_id>/read", methods=["POST"])
@login_required
def mark_read(notification_id):
    user = get_current_user()
    notif = Notification.query.get_or_404(notification_id)
    if notif.user_id != user.id:
        abort(403)

    _, error = mark_notification_read(notification_id, user.id)
    if error:
        flash(error, "error")
    else:
        flash("Notification marked as read.", "success")
    return redirect(url_for("notifications.notifications_list"))
