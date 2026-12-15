"""Authentication and authorization helpers for BorrowBack."""

from functools import wraps

from flask import flash, redirect, session

from ..models import User


def get_current_user():
    """Return the currently logged-in User or None."""
    user_id = session.get("user_id")
    if not user_id:
        return None
    return User.query.session.get(User, user_id)


def login_required(view):
    """Redirect unauthenticated users to the login page."""

    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if get_current_user() is None:
            flash("Please log in to continue.", "error")
            return redirect("/login")
        return view(*args, **kwargs)

    return wrapped_view
