"""Tests for schema creation, constraints, and ORM relationships."""

import unittest

from sqlalchemy import inspect, text
from sqlalchemy.exc import IntegrityError

from app import create_app
from app.extensions import db
from app.models import BorrowRequest, Item, Notification, Review, User


class DatabaseSchemaTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app(
            {
                "TESTING": True,
                "SQLALCHEMY_DATABASE_URI": "sqlite://",
            }
        )
        self.app_context = self.app.app_context()
        self.app_context.push()
        db.create_all()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        db.engine.dispose()
        self.app_context.pop()

    def test_creates_all_required_tables(self):
        self.assertEqual(
            set(inspect(db.engine).get_table_names()),
            {"users", "items", "borrow_requests", "reviews", "notifications"},
        )
        self.assertEqual(db.session.execute(text("PRAGMA foreign_keys")).scalar_one(), 1)

    def test_foreign_keys_and_relationships_round_trip(self):
        owner = User(name="Schema Owner", email="owner@example.invalid", college_id="OWNER-1")
        borrower = User(
            name="Schema Borrower",
            email="borrower@example.invalid",
            college_id="BORROWER-1",
        )
        item = Item(owner=owner, name="Test item", category="Study")
        request = BorrowRequest(item=item, borrower=borrower, requested_days=3)
        review = Review(
            request=request,
            reviewer=borrower,
            reviewee=owner,
            rating=5,
            comment="Schema test",
        )
        notification = Notification(user=owner, notification_type="schema-test", message="Test")
        db.session.add_all([owner, borrower, item, request, review, notification])
        db.session.commit()

        self.assertEqual(item.owner, owner)
        self.assertEqual(request.item, item)
        self.assertEqual(request.borrower, borrower)
        self.assertEqual(review.request, request)
        self.assertEqual(review.reviewer, borrower)
        self.assertEqual(review.reviewee, owner)
        self.assertEqual(notification.user, owner)

    def test_unique_user_identifiers_are_enforced(self):
        db.session.add(
            User(name="First", email="same@example.invalid", college_id="COLLEGE-1")
        )
        db.session.commit()
        db.session.add(
            User(name="Second", email="same@example.invalid", college_id="COLLEGE-2")
        )
        with self.assertRaises(IntegrityError):
            db.session.commit()
        db.session.rollback()

        db.session.add(
            User(name="Third", email="third@example.invalid", college_id="COLLEGE-1")
        )
        with self.assertRaises(IntegrityError):
            db.session.commit()
        db.session.rollback()

    def test_foreign_key_rejects_missing_owner(self):
        db.session.add(
            Item(owner_id=99999, name="Orphan", category="Schema test")
        )
        with self.assertRaises(IntegrityError):
            db.session.commit()
        db.session.rollback()

    def _create_review_participants(self):
        reviewer = User(
            name="Reviewer", email="reviewer@example.invalid", college_id="REVIEWER-1"
        )
        reviewee = User(
            name="Reviewee", email="reviewee@example.invalid", college_id="REVIEWEE-1"
        )
        item = Item(owner=reviewee, name="Reviewed item", category="Other")
        request = BorrowRequest(item=item, borrower=reviewer)
        db.session.add_all([reviewer, reviewee, item, request])
        db.session.commit()
        return request.id, reviewer.id, reviewee.id

    def test_rating_must_be_between_one_and_five(self):
        request_id, reviewer_id, reviewee_id = self._create_review_participants()
        db.session.add(
            Review(
                request_id=request_id,
                reviewer_id=reviewer_id,
                reviewee_id=reviewee_id,
                rating=6,
            )
        )
        with self.assertRaises(IntegrityError):
            db.session.commit()
        db.session.rollback()

    def test_duplicate_review_for_request_and_reviewer_is_rejected(self):
        request_id, reviewer_id, reviewee_id = self._create_review_participants()
        db.session.add(
            Review(
                request_id=request_id,
                reviewer_id=reviewer_id,
                reviewee_id=reviewee_id,
                rating=4,
            )
        )
        db.session.commit()
        db.session.add(
            Review(
                request_id=request_id,
                reviewer_id=reviewer_id,
                reviewee_id=reviewee_id,
                rating=3,
            )
        )
        with self.assertRaises(IntegrityError):
            db.session.commit()
        db.session.rollback()

    def test_app_registers_health_route(self):
        rules = {rule.rule for rule in self.app.url_map.iter_rules()}
        self.assertIn("/health", rules)


if __name__ == "__main__":
    unittest.main()
