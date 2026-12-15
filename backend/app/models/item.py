"""Item model placeholder for BorrowBack.

Future responsibility:
    Represent lendable campus items (name, category, description,
    availability status, image path, and owner user ID).
"""


class Item:
    """Placeholder Item entity (no database table created yet).

    TODO:
        - Define SQL/SQLite schema columns and foreign key to users.
        - Support filtering by category, status, and search query.
    """

    def __init__(self, id=None, item_name=None, category=None, status="available", owner_id=None):
        """Initialize a placeholder Item object."""
        self.id = id
        self.item_name = item_name
        self.category = category
        self.status = status
        self.owner_id = owner_id

    @classmethod
    def list_all(cls):
        """Return all campus items.

        TODO: Query the items table in SQLite.
        """
        raise NotImplementedError("Item listing is not implemented yet.")
