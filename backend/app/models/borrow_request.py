"""BorrowRequest model placeholder for BorrowBack.

Future responsibility:
    Represent borrow requests between a borrower and an item owner,
    including requested dates, approval status, and handover/return state.
"""


class BorrowRequest:
    """Placeholder BorrowRequest entity (no database table created yet).

    TODO:
        - Define SQL/SQLite schema with item_id, borrower_id, owner_id, and status.
        - Track request lifecycle states (pending, approved, declined, returned).
    """

    def __init__(self, id=None, item_id=None, borrower_id=None, status="pending"):
        """Initialize a placeholder BorrowRequest object."""
        self.id = id
        self.item_id = item_id
        self.borrower_id = borrower_id
        self.status = status

    def save(self):
        """Persist borrow request changes.

        TODO: Insert or update row in borrow_requests table.
        """
        raise NotImplementedError("BorrowRequest persistence is not implemented yet.")
