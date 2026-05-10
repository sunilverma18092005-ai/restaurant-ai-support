"""Customer-facing pages and menu APIs."""

from flask import Blueprint, jsonify, render_template, request

from models import ContactMessage, MenuItem, Offer, Order, Review, db

menu_bp = Blueprint("menu", __name__)


@menu_bp.route("/")
def home():
    """Landing page with featured dishes, stats, offers, and AI preview."""
    specials = MenuItem.query.filter_by(featured=True, available=True).limit(6).all()
    offers = Offer.query.filter_by(active=True).all()
    reviews = Review.query.filter_by(approved=True).order_by(Review.created_at.desc()).limit(3).all()
    return render_template("index.html", specials=specials, offers=offers, reviews=reviews, title="Home")


@menu_bp.route("/about")
def about():
    """Restaurant story, chefs, timeline, and gallery."""
    return render_template("about.html", title="About")


@menu_bp.route("/menu")
def menu():
    """Dynamic menu with search and category filtering."""
    query = request.args.get("q", "").strip()
    category = request.args.get("category", "").strip()
    items_query = MenuItem.query.filter_by(available=True)
    if query:
        like = f"%{query}%"
        items_query = items_query.filter(
            (MenuItem.name.ilike(like)) | (MenuItem.description.ilike(like)) | (MenuItem.diet.ilike(like))
        )
    if category:
        items_query = items_query.filter_by(category=category)
    items = items_query.order_by(MenuItem.category, MenuItem.name).all()
    categories = [row[0] for row in db.session.query(MenuItem.category).distinct().order_by(MenuItem.category)]
    offers = Offer.query.filter_by(active=True).all()
    return render_template("menu.html", items=items, categories=categories, selected_category=category, query=query, offers=offers, title="Menu")


@menu_bp.route("/tracking")
def tracking():
    """Live order tracking UI."""
    return render_template("tracking.html", title="Order Tracking")


@menu_bp.route("/reviews", methods=["GET", "POST"])
def reviews():
    """Display and collect customer reviews."""
    if request.method == "POST":
        db.session.add(Review(name=request.form["name"], rating=int(request.form["rating"]), message=request.form["message"]))
        db.session.commit()
    reviews_data = Review.query.filter_by(approved=True).order_by(Review.created_at.desc()).all()
    return render_template("reviews.html", reviews=reviews_data, title="Reviews")


@menu_bp.route("/contact", methods=["GET", "POST"])
def contact():
    """Contact page and support message storage."""
    if request.method == "POST":
        db.session.add(ContactMessage(name=request.form["name"], email=request.form["email"], subject=request.form["subject"], message=request.form["message"]))
        db.session.commit()
    return render_template("contact.html", title="Contact")


@menu_bp.get("/api/order/<tracking_code>")
def api_order(tracking_code):
    """Return order status for the tracking widget."""
    order = Order.query.filter_by(tracking_code=tracking_code.upper()).first()
    if not order:
        return jsonify({"error": "Order not found. Try SVA-2048, SVA-3141, or SVA-7777."}), 404
    return jsonify({
        "tracking_code": order.tracking_code,
        "customer_name": order.customer_name,
        "items": order.items,
        "status": order.status,
        "eta": order.eta,
        "total": order.total,
    })
