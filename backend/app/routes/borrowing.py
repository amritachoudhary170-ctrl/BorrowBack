"""Borrowing request workflow and history routes."""

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from ..models import BorrowRequest, Item
from ..services.borrowing_service import (
    approve_request,
    cancel_request,
    create_borrow_request,
    mark_overdue_requests,
    reject_request,
    return_request,
)
from ..utils.permissions import get_current_user, login_required

borrowing_bp = Blueprint("borrowing", __name__)


@borrowing_bp.route("/requests")
@borrowing_bp.route("/borrowrequest.html")
@borrowing_bp.route("/borrowingdetails.html")
@login_required
def requests_list():
    user = get_current_user()
    mark_overdue_requests()

    incoming = (
        BorrowRequest.query.join(Item)
        .filter(Item.owner_id == user.id)
        .order_by(BorrowRequest.created_at.desc())
        .all()
    )
    outgoing = (
        BorrowRequest.query.filter_by(borrower_id=user.id)
        .order_by(BorrowRequest.created_at.desc())
        .all()
    )
    return render_template("borrowrequest.html", incoming=incoming, outgoing=outgoing)


@borrowing_bp.route("/items/<int:item_id>/request", methods=["POST"])
@login_required
def request_item(item_id):
    user = get_current_user()
    item = Item.query.get_or_404(item_id)
    requested_days = request.form.get("requested_days", 3)

    req, error = create_borrow_request(item, user, requested_days)
    if error:
        flash(error, "error")
        return redirect(url_for("items.item_details", item_id=item.id))

    flash("Borrow request sent!", "success")
    return redirect(url_for("borrowing.requests_list"))


@borrowing_bp.route("/requests/<int:request_id>/approve", methods=["POST"])
@login_required
def approve(request_id):
    user = get_current_user()
    borrow_request = BorrowRequest.query.get_or_404(request_id)
    if borrow_request.item.owner_id != user.id:
        abort(403)

    _, error = approve_request(borrow_request, user)
    if error:
        flash(error, "error")
    else:
        flash("Borrow request approved.", "success")
    return redirect(url_for("borrowing.requests_list"))


@borrowing_bp.route("/requests/<int:request_id>/reject", methods=["POST"])
@login_required
def reject(request_id):
    user = get_current_user()
    borrow_request = BorrowRequest.query.get_or_404(request_id)
    if borrow_request.item.owner_id != user.id:
        abort(403)

    _, error = reject_request(borrow_request, user)
    if error:
        flash(error, "error")
    else:
        flash("Borrow request rejected.", "success")
    return redirect(url_for("borrowing.requests_list"))


@borrowing_bp.route("/requests/<int:request_id>/return", methods=["POST"])
@login_required
def mark_returned(request_id):
    user = get_current_user()
    borrow_request = BorrowRequest.query.get_or_404(request_id)
    if user.id not in (borrow_request.item.owner_id, borrow_request.borrower_id):
        abort(403)

    condition_after = request.form.get("condition_after")
    _, error = return_request(borrow_request, user, condition_after=condition_after)
    if error:
        flash(error, "error")
    else:
        flash("Item marked as returned.", "success")
    return redirect(url_for("borrowing.requests_list"))


@borrowing_bp.route("/requests/<int:request_id>/cancel", methods=["POST"])
@login_required
def cancel(request_id):
    user = get_current_user()
    borrow_request = BorrowRequest.query.get_or_404(request_id)
    if borrow_request.borrower_id != user.id:
        abort(403)

    _, error = cancel_request(borrow_request, user)
    if error:
        flash(error, "error")
    else:
        flash("Borrow request cancelled.", "success")
    return redirect(url_for("borrowing.requests_list"))


@borrowing_bp.route("/borrowing-history")
@borrowing_bp.route("/myborrowingdetails.html")
@login_required
def borrowing_history():
    user = get_current_user()
    mark_overdue_requests()

    borrowed_history = (
        BorrowRequest.query.filter_by(borrower_id=user.id)
        .order_by(BorrowRequest.created_at.desc())
        .all()
    )
    lent_history = (
        BorrowRequest.query.join(Item)
        .filter(Item.owner_id == user.id)
        .order_by(BorrowRequest.created_at.desc())
        .all()
    )
    return render_template(
        "myborrowingdetails.html",
        borrowed_history=borrowed_history,
        lent_history=lent_history,
    )


@borrowing_bp.route("/qr-handover")
@borrowing_bp.route("/qrhandover.html")
@login_required
def qr_handover():
    return render_template("qrhandover.html")


@borrowing_bp.route("/qr-return")
@borrowing_bp.route("/qrreturn.html")
@login_required
def qr_return():
    return render_template("qrreturn.html")


@borrowing_bp.route("/return-confirmation")
@borrowing_bp.route("/returnconfirmation.html")
@login_required
def return_confirmation():
    return render_template("returnconfirmation.html")


@borrowing_bp.route("/damage-report", methods=["GET", "POST"])
@borrowing_bp.route("/damagereprot.html", methods=["GET", "POST"])
@login_required
def damage_report():
    if request.method == "POST":
        flash("Damage report submitted.", "success")
        return redirect(url_for("borrowing.borrowing_history"))
    return render_template("damagereprot.html")
