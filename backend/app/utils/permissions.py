"""Permission and session guard placeholders for BorrowBack.

Future responsibility:
    Protect routes using Flask session checks and verify resource ownership
    before allowing edits, approvals, or deletions.
"""


def login_required(view_func):
    """Decorator placeholder to require an authenticated Flask session.

    TODO: Check flask.session for active user_id and redirect to login if absent.
    """
    raise NotImplementedError("login_required decorator is not implemented yet.")


def require_item_owner(user_id, item):
    """Verify that user_id is the owner of the specified item.

    TODO: Raise authorization error if item.owner_id != user_id.
    """
    raise NotImplementedError("Item ownership check is not implemented yet.")
