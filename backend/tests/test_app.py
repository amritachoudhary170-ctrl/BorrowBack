"""End-to-end and unit tests for the local BorrowBack Flask application."""

import sys
from pathlib import Path

import pytest

BACKEND_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND_ROOT))

from app import create_app
from app.config import TestingConfig
from app.extensions import db
from app.models import BorrowRequest, Item, Notification, Review, User


@pytest.fixture()
def app():
    app = create_app(TestingConfig)
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def client(app):
    return app.test_client()


def register(client, name, email, college_id, password="password123", campus="Main"):
    return client.post(
        "/register",
        data={
            "name": name,
            "email": email,
            "college_id": college_id,
            "campus": campus,
            "password": password,
            "confirm_password": password,
        },
        follow_redirects=True,
    )


def login(client, email, password="password123"):
    return client.post(
        "/login",
        data={"email": email, "password": password},
        follow_redirects=True,
    )


def test_health_route(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json() == {"status": "ok"}


def test_registration_login_logout(client, app):
    res = register(client, "Alice", "alice@campus.edu", "COL-001")
    assert res.status_code == 200
    assert b"Welcome" in res.data

    # Logout
    res = client.get("/logout", follow_redirects=True)
    assert res.status_code == 200
    assert b"logged out" in res.data

    # Duplicate email
    res = register(client, "Alice 2", "alice@campus.edu", "COL-002")
    assert res.status_code == 409

    # Duplicate college_id
    res = register(client, "Bob", "bob@campus.edu", "COL-001")
    assert res.status_code == 409

    # Login
    res = login(client, "alice@campus.edu")
    assert res.status_code == 200
    assert b"Alice" in res.data


def test_protected_routes_redirect(client):
    for path in ("/dashboard", "/profile", "/items/add", "/requests", "/notifications", "/reviews"):
        res = client.get(path)
        assert res.status_code == 302
        assert "/login" in res.headers["Location"]


def test_item_creation_ownership_and_search(client, app):
    register(client, "Owner", "owner@campus.edu", "OWN-1")
    res = client.post(
        "/items/add",
        data={
            "name": "Casio Calculator",
            "category": "Study",
            "condition": "Good",
            "location": "Library",
            "description": "Scientific calculator",
        },
        follow_redirects=True,
    )
    assert res.status_code == 200
    assert b"Casio Calculator" in res.data

    with app.app_context():
        item = Item.query.filter_by(name="Casio Calculator").first()
        assert item is not None
        item_id = item.id

    # Search & filter
    res = client.get("/explore?q=Casio&category=Study&availability=available")
    assert res.status_code == 200
    assert b"Casio Calculator" in res.data

    res = client.get("/explore?q=NonExistent")
    assert res.status_code == 200
    assert b"Casio Calculator" not in res.data

    # Another user cannot edit or delete
    client.get("/logout")
    register(client, "Other", "other@campus.edu", "OTH-1")
    res = client.get(f"/items/{item_id}/edit")
    assert res.status_code == 403
    res = client.post(f"/items/{item_id}/delete")
    assert res.status_code == 403


def test_full_borrow_return_notification_review_flow(client, app):
    # 1. Owner registers and creates an item
    register(client, "Owner", "owner@campus.edu", "OWN-2")
    client.post(
        "/items/add",
        data={"name": "Desk Lamp", "category": "Electronics", "condition": "Good", "location": "Hostel 1"},
        follow_redirects=True,
    )
    with app.app_context():
        item = Item.query.filter_by(name="Desk Lamp").first()
        item_id = item.id

    # Owner cannot request own item
    res = client.post(f"/items/{item_id}/request", data={"requested_days": 3}, follow_redirects=True)
    assert b"cannot request your own item" in res.data

    # 2. Borrower registers and requests item
    client.get("/logout")
    register(client, "Borrower", "borrower@campus.edu", "BOR-2")
    res = client.post(f"/items/{item_id}/request", data={"requested_days": 3}, follow_redirects=True)
    assert res.status_code == 200
    assert b"Borrow request sent" in res.data

    with app.app_context():
        req = BorrowRequest.query.filter_by(item_id=item_id).first()
        assert req.status == "pending"
        req_id = req.id
        owner_notifs = Notification.query.filter_by(user_id=req.item.owner_id).all()
        assert len(owner_notifs) == 1

    # 3. Owner approves request
    client.get("/logout")
    login(client, "owner@campus.edu")
    res = client.post(f"/requests/{req_id}/approve", follow_redirects=True)
    assert res.status_code == 200
    assert b"approved" in res.data

    with app.app_context():
        req = BorrowRequest.query.get(req_id)
        assert req.status == "approved"
        assert req.item.is_available is False

    # 4. Borrower cannot review before return
    client.get("/logout")
    login(client, "borrower@campus.edu")
    res = client.post(
        "/reviews/add",
        data={"request_id": req_id, "rating": 5, "comment": "Great!"},
        follow_redirects=True,
    )
    assert b"only be submitted after the item is returned" in res.data

    # 5. Return item
    res = client.post(f"/requests/{req_id}/return", data={"condition_after": "Good"}, follow_redirects=True)
    assert res.status_code == 200
    assert b"marked as returned" in res.data

    with app.app_context():
        req = BorrowRequest.query.get(req_id)
        assert req.status == "returned"
        assert req.item.is_available is True

    # 6. Borrower leaves review -> owner trust score updates
    res = client.post(
        "/reviews/add",
        data={"request_id": req_id, "rating": 5, "comment": "Super helpful!"},
        follow_redirects=True,
    )
    assert res.status_code == 200
    assert b"Trust score updated" in res.data

    # Duplicate review blocked
    res = client.post(
        "/reviews/add",
        data={"request_id": req_id, "rating": 4, "comment": "Again"},
        follow_redirects=True,
    )
    assert b"already submitted a review" in res.data

    with app.app_context():
        owner = User.query.filter_by(email="owner@campus.edu").first()
        assert float(owner.trust_score) == 5.0
