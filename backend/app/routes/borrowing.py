"""Borrowing workflow routes placeholder for BorrowBack.

Future responsibility:
    Handle borrow requests, owner approvals/declines, return confirmation,
    and borrowing history for requests.html and borrowing-history.html.
"""


def list_requests_route():
    """Handle GET /requests.

    TODO: Load incoming and outgoing requests and render requests.html.
    """
    raise NotImplementedError("Borrow requests route is not implemented yet.")


def create_borrow_request_route(item_id):
    """Handle POST /items/<item_id>/request.

    TODO: Create borrow request via borrowing_service.
    """
    raise NotImplementedError("Create borrow request route is not implemented yet.")


def borrowing_history_route():
    """Handle GET /borrowing-history.

    TODO: Render borrowing-history.html with past user records.
    """
    raise NotImplementedError("Borrowing history route is not implemented yet.")
