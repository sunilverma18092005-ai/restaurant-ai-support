"""Admin dashboard and management routes."""

from functools import wraps

from flask import Blueprint, Response, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from models import ContactMessage, MenuItem, Offer, Order, Reservation, Review, User, db

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


def admin_required(view):
    """Allow only authenticated admin users into admin routes."""
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != "admin":
            flash("Admin access is required.", "danger")
            return redirect(url_for("auth.login"))
        return view(*args, **kwargs)
    return wrapped


@admin_bp.route("/", methods=["GET", "POST"])
@login_required
@admin_required
def dashboard():
    """Analytics dashboard plus menu, booking, order, offer, and review management."""
    if request.method == "POST":
        action = request.form.get("action")
        if action == "booking_status":
            reservation = Reservation.query.get_or_404(request.form["reservation_id"])
            reservation.status = request.form["status"]
            flash("Reservation status updated.", "success")
        elif action == "add_menu":
            db.session.add(MenuItem(
                name=request.form["name"],
                category=request.form["category"],
                description=request.form["description"],
                price=float(request.form["price"]),
                diet=request.form["diet"],
                badge=request.form["badge"],
                featured=bool(request.form.get("featured")),
            ))
            flash("Menu item added.", "success")
        elif action == "delete_menu":
            db.session.delete(MenuItem.query.get_or_404(request.form["item_id"]))
            flash("Menu item deleted.", "info")
        elif action == "order_status":
            order = Order.query.get_or_404(request.form["order_id"])
            order.status = request.form["status"]
            order.eta = request.form["eta"]
            flash("Order updated.", "success")
        elif action == "add_offer":
            db.session.add(Offer(title=request.form["title"], description=request.form["description"], code=request.form["code"], discount=request.form["discount"]))
            flash("Offer added.", "success")
        elif action == "moderate_review":
            review = Review.query.get_or_404(request.form["review_id"])
            review.approved = not review.approved
            flash("Review moderation updated.", "success")
        db.session.commit()
        return redirect(url_for("admin.dashboard"))

    stats = {
        "customers": User.query.filter_by(role="customer").count(),
        "orders": Order.query.count(),
        "revenue": sum(order.total for order in Order.query.all()),
        "reservations": Reservation.query.count(),
        "reviews": Review.query.count(),
        "pending": Reservation.query.filter_by(status="Pending").count(),
    }
    return render_template(
        "admin_dashboard.html",
        stats=stats,
        reservations=Reservation.query.order_by(Reservation.created_at.desc()).all(),
        menu_items=MenuItem.query.order_by(MenuItem.category, MenuItem.name).all(),
        orders=Order.query.order_by(Order.created_at.desc()).all(),
        reviews=Review.query.order_by(Review.created_at.desc()).all(),
        offers=Offer.query.all(),
        messages=ContactMessage.query.order_by(ContactMessage.created_at.desc()).limit(5).all(),
        title="Admin Dashboard",
    )


@admin_bp.get("/export/bookings")
@login_required
@admin_required
def export_bookings():
    """Export reservations as CSV for business reporting."""
    rows = ["id,name,email,phone,guests,date,time,status"]
    for item in Reservation.query.order_by(Reservation.created_at.desc()).all():
        rows.append(f"{item.id},{item.name},{item.email},{item.phone},{item.guests},{item.date},{item.time},{item.status}")
    return Response("\n".join(rows), mimetype="text/csv", headers={"Content-Disposition": "attachment; filename=swadverse_bookings.csv"})
