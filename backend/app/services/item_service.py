"""Item service placeholder for BorrowBack.

Future responsibility:
    Manage item creation, editing, search/filtering, and image upload handling.
"""


def create_item(owner_id, item_name, category, description, image_file=None):
    """Create a new campus item listing.

    TODO:
        - Validate fields and optional image file extension via validators.py.
        - Save uploaded file safely using werkzeug.utils.secure_filename.
        - Insert item record into SQLite.
    """
    raise NotImplementedError("Item creation service is not implemented yet.")


def update_item(item_id, owner_id, updates):
    """Update an existing campus item listing.

    TODO:
        - Check item ownership via permissions.py.
        - Update allowed columns in SQLite.
    """
    raise NotImplementedError("Item update service is not implemented yet.")
