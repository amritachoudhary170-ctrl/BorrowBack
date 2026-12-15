"""Item routes placeholder for BorrowBack.

Future responsibility:
    Handle explore/search, item details, add item, and edit item routes
    for explore.html, item-details.html, add-item.html, and edit-item.html.
"""


def explore_items_route():
    """Handle GET /explore.

    TODO: Query items via item_service and render explore.html.
    """
    raise NotImplementedError("Explore items route is not implemented yet.")


def item_details_route(item_id):
    """Handle GET /items/<item_id>.

    TODO: Fetch item details and render item-details.html.
    """
    raise NotImplementedError("Item details route is not implemented yet.")


def add_item_route():
    """Handle GET/POST /items/add.

    TODO: Render add-item.html and process item creation + upload on POST.
    """
    raise NotImplementedError("Add item route is not implemented yet.")


def edit_item_route(item_id):
    """Handle GET/POST /items/<item_id>/edit.

    TODO: Verify ownership via permissions.py and update item via item_service.
    """
    raise NotImplementedError("Edit item route is not implemented yet.")
