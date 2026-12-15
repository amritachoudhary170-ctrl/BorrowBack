"""Borrowing workflow service placeholder for BorrowBack.

Future responsibility:
    Coordinate borrow requests, owner approvals/declines, handovers, and returns.
"""


def submit_borrow_request(item_id, borrower_id, return_date, note=""):
    """Submit a borrow request for an available item.

    TODO:
        - Verify item availability.
        - Insert BorrowRequest record and trigger owner notification.
    """
    raise NotImplementedError("Borrow request service is not implemented yet.")


def respond_to_request(request_id, owner_id, decision):
    """Approve or decline an incoming borrow request.

    TODO:
        - Verify owner permission.
        - Update request and item availability status atomically.
    """
    raise NotImplementedError("Borrow request decision service is not implemented yet.")
