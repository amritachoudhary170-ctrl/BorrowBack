"""User model placeholder for BorrowBack.

Future responsibility:
    Represent verified campus users (name, campus email, password hash,
    verification status, campus/hostel, and trust rating).
"""


class User:
    """Placeholder User entity (no database table created yet).

    TODO:
        - Define SQL/SQLite schema columns and constraints.
        - Store password hashes via werkzeug.security (never plaintext).
        - Implement persistence helper methods once DB layer is added.
    """

    def __init__(self, id=None, name=None, email=None, campus=None):
        """Initialize a placeholder User object."""
        self.id = id
        self.name = name
        self.email = email
        self.campus = campus

    @classmethod
    def find_by_email(cls, email):
        """Look up a user by campus email.

        TODO: Query the users table in SQLite.
        """
        raise NotImplementedError("User lookup is not implemented yet.")
