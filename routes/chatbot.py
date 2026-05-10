"""AI support routes with predefined intent-based replies."""

from datetime import datetime

from flask import Blueprint, jsonify, render_template, request
from flask_login import current_user

from models import MenuItem, Offer

chatbot_bp = Blueprint("chatbot", __name__)


INTENTS = [
    (("time", "open", "hours", "timing"), "We are open Monday to Thursday 11 AM - 10 PM, and Friday to Sunday 11 AM - midnight."),
    (("reservation", "book", "table"), "I can help. Go to Table Booking, choose your date, time, and number of guests. Our team will confirm your booking."),
    (("vegan", "plant", "vegetarian"), "For vegetarian options, try Paneer Tikka, Paneer Butter Masala, Veg Biryani, Masala Dosa, or Chole Bhature."),
    (("best", "recommend", "suggest", "popular"), "Our most popular dishes are Butter Chicken, Hyderabadi Chicken Biryani, Paneer Tikka, Masala Dosa, and Gulab Jamun."),
    (("order", "track", "delivery", "status"), "Use the Order Tracking page with codes like SVA-2048, SVA-3141, or SVA-7777 for a live ETA."),
    (("price", "cost", "budget"), "Starters start from Rs. 199, main dishes from Rs. 179, desserts from Rs. 119, and drinks from Rs. 79."),
    (("offer", "discount", "deal"), "Active offers include DINNER15 for 15% off early dinner bookings and BIRTHDAY for one free dessert."),
    (("location", "located", "address", "map", "parking"), "We are at 56 Dukan, New Palasia, Indore, Madhya Pradesh. Parking is available near the restaurant."),
    (("allergy", "gluten", "nut"), "Tell us your allergy during booking. Our host team flags it for the kitchen before you arrive."),
]


def build_reply(message):
    """Return a friendly answer based on keyword intent matching."""
    text = message.lower()
    for keywords, reply in INTENTS:
        if any(keyword in text for keyword in keywords):
            return reply

    dish = MenuItem.query.filter(MenuItem.name.ilike(f"%{message}%")).first()
    if dish:
        return f"{dish.name} is a {dish.diet.lower()} {dish.category.lower()} priced at Rs. {dish.price:.0f}. {dish.description}"

    offer = Offer.query.filter_by(active=True).first()
    if offer:
        return f"I can help with bookings, menus, offers, timing, location, and orders. Current offer: {offer.title} with code {offer.code}."
    return "I can help with bookings, menus, offers, timing, location, allergies, and live order tracking."


@chatbot_bp.route("/ai-support")
def support():
    """Full AI support page."""
    welcome_name = current_user.name if current_user.is_authenticated else "guest"
    return render_template("chatbot.html", welcome_name=welcome_name, title="AI Support")


@chatbot_bp.post("/api/chat")
def api_chat():
    """JSON endpoint consumed by the support page and floating chatbot."""
    data = request.get_json() or {}
    message = data.get("message", "").strip()
    if not message:
        return jsonify({"reply": "Send me a question and I will route the right answer.", "timestamp": datetime.now().strftime("%H:%M")})
    return jsonify({"reply": build_reply(message), "timestamp": datetime.now().strftime("%H:%M")})


@chatbot_bp.get("/api/recommendations")
def api_recommendations():
    """Return simple AI-style food recommendations."""
    mood = request.args.get("mood", "").lower()
    query = MenuItem.query.filter_by(available=True)
    if "vegan" in mood or "light" in mood:
        query = query.filter(MenuItem.diet.ilike("%vegan%"))
    elif "sweet" in mood:
        query = query.filter_by(category="Desserts")
    elif "premium" in mood:
        query = query.filter_by(featured=True)
    items = query.limit(3).all()
    return jsonify([{"name": item.name, "price": item.price, "badge": item.badge} for item in items])
