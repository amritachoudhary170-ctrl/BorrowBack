"""Review model placeholder for BorrowBack.

Future responsibility:
    Represent post-return ratings and written reviews between campus peers.
"""


class Review:
    """Placeholder Review entity (no database table created yet).

    TODO:
        - Define SQL/SQLite schema with reviewer_id, target_user_id, item_id, rating, and comment.
        - Validate rating bounds (1 to 5).
    """

    def __init__(self, id=None, reviewer_id=None, target_user_id=None, rating=None, comment=None):
        """Initialize a placeholder Review object."""
        self.id = id
        self.reviewer_id = reviewer_id
        self.target_user_id = target_user_id
        self.rating = rating
        self.comment = comment

    def save(self):
        """Persist a review record.

        TODO: Insert row into reviews table.
        """
        raise NotImplementedError("Review persistence is not implemented yet.")
