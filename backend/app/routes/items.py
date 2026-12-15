"""Item listing, detail, creation, editing, deletion, and upload routes."""

from flask import (
    Blueprint,
    abort,
    current_app,
    flash,
    redirect,
    render_template,
    request,
    send_from_directory,
    url_for,
)

from ..models import Item
from ..services.item_service import (
    create_item,
    delete_item,
    save_item_image,
    search_items,
    update_item,
)
from ..utils.permissions import get_current_user, login_required
from ..utils.validators import validate_item_form

items_bp = Blueprint("items", __name__)


@items_bp.route("/uploads/<path:filename>")
def uploaded_file(filename):
    """Serve locally uploaded item images."""
    return send_from_directory(current_app.config["UPLOAD_FOLDER"], filename)


@items_bp.route("/explore")
@items_bp.route("/browseitem.html")
def explore():
    q = request.args.get("q", "")
    category = request.args.get("category", "all")
    condition = request.args.get("condition", "all")
    location = request.args.get("location", "")
    availability = request.args.get("availability", "all")

    items = search_items(
        q=q,
        category=category,
        condition=condition,
        location=location,
        availability=availability,
    )
    return render_template(
        "browseitem.html",
        items=items,
        q=q,
        category=category,
        condition=condition,
        location=location,
        availability=availability,
    )


@items_bp.route("/items/<int:item_id>")
def item_details(item_id):
    item = Item.query.get_or_404(item_id)
    return render_template("utemsdetail.html", item=item)


@items_bp.route("/utemsdetail.html")
def item_details_fallback():
    item_id = request.args.get("id", type=int)
    item = Item.query.get_or_404(item_id) if item_id else Item.query.order_by(Item.created_at.desc()).first()
    if item is None:
        return redirect(url_for("items.explore"))
    return render_template("utemsdetail.html", item=item)


@items_bp.route("/items/add", methods=["GET", "POST"])
@items_bp.route("/lisstitems.html", methods=["GET", "POST"])
@login_required
def add_item():
    user = get_current_user()
    if request.method == "POST":
        name = request.form.get("name") or request.form.get("item_name", "")
        category = request.form.get("category", "")
        description = request.form.get("description", "")
        condition = request.form.get("condition", "Good")
        location = request.form.get("location", "")

        errors = validate_item_form(name, category)
        if errors:
            for err in errors:
                flash(err, "error")
            return render_template("lisstitems.html"), 400

        image_file = request.files.get("image")
        image_path, img_error = save_item_image(image_file)
        if img_error:
            flash(img_error, "error")
            return render_template("lisstitems.html"), 400

        item = create_item(
            owner_id=user.id,
            name=name,
            category=category,
            description=description,
            condition=condition,
            location=location,
            image_path=image_path,
        )
        flash("Item listed successfully!", "success")
        return redirect(url_for("items.item_details", item_id=item.id))

    return render_template("lisstitems.html")


@items_bp.route("/items/<int:item_id>/edit", methods=["GET", "POST"])
@login_required
def edit_item(item_id):
    user = get_current_user()
    item = Item.query.get_or_404(item_id)
    if item.owner_id != user.id:
        abort(403)

    if request.method == "POST":
        name = request.form.get("name") or request.form.get("item_name", "")
        category = request.form.get("category") or item.category
        description = request.form.get("description", "")
        condition = request.form.get("condition") or item.condition or "Good"
        location = request.form.get("location") or item.location or ""
        if "status" in request.form:
            is_available = request.form.get("status") == "available"
        else:
            is_available = request.form.get("is_available") == "on"

        errors = validate_item_form(name, category)
        if errors:
            for err in errors:
                flash(err, "error")
            return render_template("myitems.html", item=item), 400

        image_file = request.files.get("image")
        image_path, img_error = save_item_image(image_file)
        if img_error:
            flash(img_error, "error")
            return render_template("myitems.html", item=item), 400

        update_item(
            item=item,
            name=name,
            category=category,
            description=description,
            condition=condition,
            location=location,
            is_available=is_available,
            image_path=image_path,
        )
        flash("Item updated successfully!", "success")
        return redirect(url_for("items.item_details", item_id=item.id))

    return render_template("myitems.html", item=item)


@items_bp.route("/my-items")
@items_bp.route("/myitems.html")
@login_required
def my_items():
    user = get_current_user()
    items = Item.query.filter_by(owner_id=user.id).order_by(Item.created_at.desc()).all()
    return render_template("myitems.html", items=items, item=None)


@items_bp.route("/items/<int:item_id>/delete", methods=["POST"])
@login_required
def delete_item_route(item_id):
    user = get_current_user()
    item = Item.query.get_or_404(item_id)
    if item.owner_id != user.id:
        abort(403)

    success, error = delete_item(item)
    if not success:
        flash(error, "error")
        return redirect(url_for("items.item_details", item_id=item.id))

    flash("Item deleted.", "success")
    return redirect(url_for("auth.dashboard"))
