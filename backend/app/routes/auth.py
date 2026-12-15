"""Authentication, home, health, dashboard, and profile routes."""

from flask import Blueprint, flash, jsonify, redirect, render_template, request, session, url_for

from ..extensions import db
from ..models import BorrowRequest, Item, Notification, Review
from ..services.auth_service import authenticate_user, register_user
from ..services.borrowing_service import mark_overdue_requests
from ..utils.permissions import get_current_user, login_required
from ..utils.validators import validate_registration

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/")
@auth_bp.route("/index.html")
@auth_bp.route("/landdingpage.html")
def index():
    featured_items = Item.query.order_by(Item.created_at.desc()).limit(6).all()
    return render_template("landdingpage.html", featured_items=featured_items, recent_items=featured_items)


@auth_bp.route("/health")
def health():
    return jsonify({"status": "ok"}), 200


@auth_bp.route("/login", methods=["GET", "POST"])
@auth_bp.route("/login.html", methods=["GET", "POST"])
@auth_bp.route("/logiin.html", methods=["GET", "POST"])
def login():
    if get_current_user() is not None:
        return redirect(url_for("auth.dashboard"))

    if request.method == "POST":
        email = request.form.get("email", "")
        password = request.form.get("password", "")
        user = authenticate_user(email, password)
        if user is None:
            flash("Invalid email or password.", "error")
            return render_template("logiin.html"), 401

        session.clear()
        session["user_id"] = user.id
        flash(f"Welcome back, {user.name}!", "success")
        return redirect(url_for("auth.dashboard"))

    return render_template("logiin.html")


@auth_bp.route("/register", methods=["GET", "POST"])
@auth_bp.route("/register.html", methods=["GET", "POST"])
def register():
    if get_current_user() is not None:
        return redirect(url_for("auth.dashboard"))

    if request.method == "POST":
        name = request.form.get("name", "")
        email = request.form.get("email", "")
        college_id = request.form.get("college_id", "")
        campus = request.form.get("campus", "")
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password")

        errors = validate_registration(name, email, college_id, password, confirm_password)
        if errors:
            for err in errors:
                flash(err, "error")
            return render_template("register.html"), 400

        user, error = register_user(name, email, college_id, password, campus)
        if error:
            flash(error, "error")
            return render_template("register.html"), 409

        session.clear()
        session["user_id"] = user.id
        flash("Account created successfully! Welcome to BorrowBack.", "success")
        return redirect(url_for("auth.dashboard"))

    return render_template("register.html")


@auth_bp.route("/logout", methods=["GET", "POST"])
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("auth.login"))


@auth_bp.route("/dashboard")
@auth_bp.route("/dashboard.html")
@auth_bp.route("/dashboaard.html")
@login_required
def dashboard():
    user = get_current_user()
    mark_overdue_requests()

    my_items = Item.query.filter_by(owner_id=user.id).order_by(Item.created_at.desc()).all()
    active_borrowings = (
        BorrowRequest.query.filter(
            BorrowRequest.borrower_id == user.id,
            BorrowRequest.status.in_(["approved", "borrowed", "overdue"]),
        )
        .order_by(BorrowRequest.created_at.desc())
        .all()
    )
    incoming_pending = (
        BorrowRequest.query.join(Item)
        .filter(Item.owner_id == user.id, BorrowRequest.status == "pending")
        .order_by(BorrowRequest.created_at.desc())
        .all()
    )
    outgoing_pending = (
        BorrowRequest.query.filter_by(borrower_id=user.id, status="pending")
        .order_by(BorrowRequest.created_at.desc())
        .all()
    )
    unread_notifications = (
        Notification.query.filter_by(user_id=user.id, is_read=False)
        .order_by(Notification.created_at.desc())
        .limit(5)
        .all()
    )
    return render_template(
        "dashboaard.html",
        user=user,
        my_items=my_items,
        active_borrowings=active_borrowings,
        incoming_pending=incoming_pending,
        outgoing_pending=outgoing_pending,
        unread_notifications=unread_notifications,
    )


@auth_bp.route("/profile")
@auth_bp.route("/profile.html")
@login_required
def profile():
    user = get_current_user()
    listed_items = Item.query.filter_by(owner_id=user.id).order_by(Item.created_at.desc()).all()
    borrowed_count = BorrowRequest.query.filter_by(borrower_id=user.id, status="returned").count()
    lent_count = (
        BorrowRequest.query.join(Item)
        .filter(Item.owner_id == user.id, BorrowRequest.status == "returned")
        .count()
    )
    reviews_received = (
        Review.query.filter_by(reviewee_id=user.id)
        .order_by(Review.created_at.desc())
        .all()
    )
    return render_template(
        "profile.html",
        user=user,
        listed_items=listed_items,
        borrowed_count=borrowed_count,
        lent_count=lent_count,
        reviews_received=reviews_received,
    )


@auth_bp.route("/profile/edit", methods=["POST"])
@login_required
def edit_profile():
    user = get_current_user()
    name = request.form.get("name", "").strip()
    campus = request.form.get("campus", "").strip()
    if not name:
        flash("Display name is required.", "error")
        return redirect(url_for("auth.profile"))
    user.name = name
    user.campus = campus if campus else None
    db.session.commit()
    flash("Profile updated successfully!", "success")
    return redirect(url_for("auth.profile"))


@auth_bp.route("/college-verification", methods=["GET", "POST"])
@auth_bp.route("/collegeverification.html", methods=["GET", "POST"])
@login_required
def college_verification():
    user = get_current_user()
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        if email:
            flash(f"Verification request submitted for {email}.", "success")
        return redirect(url_for("auth.dashboard"))
    return render_template("collegeverification.html", user=user)
