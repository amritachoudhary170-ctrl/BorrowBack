"""Insert clearly marked, repeatable demo-only users and items."""

import sys
from pathlib import Path

BACKEND_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND_ROOT))

from app import create_app
from app.extensions import db
from app.models import Item, User


DEMO_USERS = (
    {
        "name": "DEMO DATA: Campus Owner",
        "email": "demo-owner@borrowback.invalid",
        "college_id": "DEMO-OWNER-001",
        "campus": "DEMO CAMPUS",
    },
    {
        "name": "DEMO DATA: Campus Borrower",
        "email": "demo-borrower@borrowback.invalid",
        "college_id": "DEMO-BORROWER-001",
        "campus": "DEMO CAMPUS",
    },
)

DEMO_ITEMS = (
    {
        "name": "DEMO DATA: Scientific Calculator",
        "category": "Study",
        "description": "Demo-only record for checking the local item schema.",
        "condition": "Good",
        "location": "DEMO CAMPUS",
    },
    {
        "name": "DEMO DATA: Desk Lamp",
        "category": "Electronics",
        "description": "Demo-only record for checking item relationships.",
        "condition": "Good",
        "location": "DEMO CAMPUS",
    },
)


def main():
    app = create_app()
    with app.app_context():
        db.create_all()
        users_by_email = {}
        inserted_users = 0
        for values in DEMO_USERS:
            user = User.query.filter_by(email=values["email"]).first()
            if user is None:
                user = User(**values)
                db.session.add(user)
                inserted_users += 1
            users_by_email[values["email"]] = user

        db.session.flush()
        owner = users_by_email["demo-owner@borrowback.invalid"]
        inserted_items = 0
        for values in DEMO_ITEMS:
            item = Item.query.filter_by(name=values["name"], owner_id=owner.id).first()
            if item is None:
                db.session.add(Item(owner=owner, **values))
                inserted_items += 1
        db.session.commit()

    print(
        "Demo seed complete (demo-only records; no passwords stored). "
        f"Inserted {inserted_users} users and {inserted_items} items."
    )


if __name__ == "__main__":
    main()
