"""Reviews and trust score routes."""

from flask import Blueprint, flash, redirect, render_template, request, url_for

from ..extensions import db
from ..models import BorrowRequest, Item, Review, User
from ..services.borrowing_service import recalculate_trust_score
from ..utils.permissions import get_current_user, login_required
from ..utils.validators import validate_rating

reviews_bp = Blueprint("reviews", __name__)


@reviews_bp.route("/reviews")
@reviews_bp.route("/trustandrelaibility.html")
@login_required
def reviews_list():
    user = get_current_user()
    reviews_received = (
        Review.query.filter_by(reviewee_id=user.id)
        .order_by(Review.created_at.desc())
        .all()
    )
    reviews_written = (
        Review.query.filter_by(reviewer_id=user.id)
        .order_by(Review.created_at.desc())
        .all()
    )

    # Returned requests where the current user was borrower or owner and hasn't reviewed yet
    returned_requests = (
        BorrowRequest.query.join(Item)
        .filter(
            BorrowRequest.status == "returned",
            (BorrowRequest.borrower_id == user.id) | (Item.owner_id == user.id),
        )
        .order_by(BorrowRequest.return_date.desc())
        .all()
    )
    reviewed_req_ids = {r.request_id for r in reviews_written}
    eligible_requests = [r for r in returned_requests if r.id not in reviewed_req_ids]

    return render_template(
        "trustandrelaibility.html",
        reviews_received=reviews_received,
        reviews_written=reviews_written,
        eligible_requests=eligible_requests,
    )


@reviews_bp.route("/reviews/add", methods=["POST"])
@login_required
def add_review():
    user = get_current_user()
    request_id = request.form.get("request_id", type=int)
    rating_raw = request.form.get("rating")
    comment = request.form.get("comment", "").strip()

    if not request_id:
        flash("Borrow request is required.", "error")
        return redirect(url_for("reviews.reviews_list"))

    borrow_request = BorrowRequest.query.get_or_404(request_id)
    if borrow_request.status != "returned":
        flash("Reviews can only be submitted after the item is returned.", "error")
        return redirect(url_for("reviews.reviews_list"))

    item = borrow_request.item
    if user.id == borrow_request.borrower_id:
        reviewee_id = item.owner_id
    elif user.id == item.owner_id:
        reviewee_id = borrow_request.borrower_id
    else:
        flash("You are not authorized to review this borrowing.", "error")
        return redirect(url_for("reviews.reviews_list"))

    existing = Review.query.filter_by(
        request_id=borrow_request.id, reviewer_id=user.id
    ).first()
    if existing is not None:
        flash("You have already submitted a review for this borrowing.", "error")
        return redirect(url_for("reviews.reviews_list"))

    rating, err = validate_rating(rating_raw)
    if err:
        flash(err, "error")
        return redirect(url_for("reviews.reviews_list"))

    review = Review()
    review.request_id = borrow_request.id
    review.reviewer_id = user.id
    review.reviewee_id = reviewee_id
    review.rating = rating
    review.comment = comment if comment else None
    db.session.add(review)
    db.session.commit()

    reviewee = db.session.get(User, reviewee_id)
    if reviewee is not None:
        recalculate_trust_score(reviewee)

    flash("Review submitted! Trust score updated.", "success")
    return redirect(url_for("reviews.reviews_list"))
