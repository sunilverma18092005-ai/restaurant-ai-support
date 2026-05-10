"""Application factory for SWADVERSE AI.

This file creates the Flask app, registers route blueprints, and seeds the
SQLite database with demo data so beginners can run the project immediately.
"""

from flask import Flask
from flask_login import LoginManager

from config import Config
from models import Admin, MenuItem, Offer, Order, Reservation, Review, User, db

login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.login_message_category = "warning"


@login_manager.user_loader
def load_user(user_id):
    """Flask-Login callback that reloads a user from the session id."""
    return User.query.get(int(user_id))


def create_app():
    """Build and configure the Flask application."""
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)

    from routes.admin import admin_bp
    from routes.auth import auth_bp
    from routes.booking import booking_bp
    from routes.chatbot import chatbot_bp
    from routes.menu import menu_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(chatbot_bp)
    app.register_blueprint(booking_bp)
    app.register_blueprint(menu_bp)
    app.register_blueprint(admin_bp)

    with app.app_context():
        db.create_all()
        seed_database()

    return app


def seed_database():
    """Insert or refresh demo data with Indian dishes and Indian prices."""
    for old_email in ("admin@nebula.ai", "admin@bharatbhojan.ai"):
        old_admin = User.query.filter_by(email=old_email).first()
        if old_admin:
            old_admin.name = "Swadverse Admin"
            old_admin.email = "admin@swadverse.ai"

    if not User.query.filter_by(email="admin@swadverse.ai").first():
        admin_user = User(name="Swadverse Admin", email="admin@swadverse.ai", role="admin")
        admin_user.set_password("admin123")
        db.session.add(admin_user)
        db.session.flush()
        db.session.add(Admin(user_id=admin_user.id, department="Operations"))

    old_demo = MenuItem.query.filter(MenuItem.name.in_(["Cosmic Truffle Ramen", "Aurora Miso Salmon"])).first()
    if old_demo:
        MenuItem.query.delete()
        Offer.query.delete()
        Order.query.delete()

    dishes = [
        ("Paneer Tikka", "Starters", "Smoky paneer cubes marinated with spices and served with mint chutney.", 249.0, "Vegetarian", True, "Best Seller", "https://commons.wikimedia.org/wiki/Special:FilePath/Paneer%20tikka.jpg"),
        ("Hara Bhara Kebab", "Starters", "Crisp spinach and green pea kebabs served with onion salad.", 199.0, "Vegetarian", False, "Veg", "https://commons.wikimedia.org/wiki/Special:FilePath/Hara%20bhara%20kebab.jpg"),
        ("Chicken 65", "Starters", "Spicy fried chicken tossed with curry leaves, garlic, and green chilli.", 299.0, "Non-Veg", True, "Spicy", "https://commons.wikimedia.org/wiki/Special:FilePath/Chicken%2065%20Dish.jpg"),
        ("Samosa", "Starters", "Crispy pastry filled with spicy potato masala and served with chutney.", 99.0, "Vegetarian", True, "Snack", "https://commons.wikimedia.org/wiki/Special:FilePath/Samosa.jpg"),
        ("Tandoori Chicken", "Starters", "Chicken marinated in curd and spices, then roasted in tandoor style.", 349.0, "Non-Veg", True, "Tandoori", "https://commons.wikimedia.org/wiki/Special:FilePath/Lucknowi%20tandoori%20chicken.jpg"),
        ("Butter Chicken", "Mains", "Creamy tomato gravy with tender chicken pieces, served with butter naan.", 429.0, "Non-Veg", True, "Popular", "https://commons.wikimedia.org/wiki/Special:FilePath/Indian%20Butter%20Chicken.jpg"),
        ("Paneer Butter Masala", "Mains", "Paneer cubes cooked in a rich tomato and cashew gravy.", 349.0, "Vegetarian", True, "Popular", "https://commons.wikimedia.org/wiki/Special:FilePath/Paneer%20Butter%20Masala.jpg"),
        ("Hyderabadi Chicken Biryani", "Mains", "Long-grain basmati rice cooked with chicken, saffron, and biryani spices.", 379.0, "Non-Veg", True, "Chef Special", "https://commons.wikimedia.org/wiki/Special:FilePath/Hyderabadi%20Biryani.jpg"),
        ("Veg Biryani", "Mains", "Basmati rice cooked with vegetables, saffron, fried onions, and raita.", 299.0, "Vegetarian", False, "Veg", "https://commons.wikimedia.org/wiki/Special:FilePath/Veg%20Biryani.JPG"),
        ("Dal Makhani", "Mains", "Slow-cooked black lentils with butter, cream, and North Indian spices.", 279.0, "Vegetarian", True, "North Indian", "https://commons.wikimedia.org/wiki/Special:FilePath/Dal-Makhani.jpg"),
        ("Rajma Chawal", "Mains", "Red kidney bean curry served with steamed rice and salad.", 249.0, "Vegetarian", False, "Comfort Food", "https://commons.wikimedia.org/wiki/Special:FilePath/Rajma%20Chawal.jpg"),
        ("Garlic Naan", "Breads", "Soft tandoori naan topped with garlic, butter, and coriander.", 89.0, "Vegetarian", False, "Bread", "https://commons.wikimedia.org/wiki/Special:FilePath/Garlic%20naan.jpg"),
        ("Masala Dosa", "South Indian", "Crispy dosa filled with potato masala, served with sambar and chutneys.", 179.0, "Vegetarian", True, "South Indian", "https://commons.wikimedia.org/wiki/Special:FilePath/Masala%20Dosa.jpg"),
        ("Chole Bhature", "North Indian", "Spicy chole served with fluffy bhature and pickle.", 229.0, "Vegetarian", False, "North Indian", "https://commons.wikimedia.org/wiki/Special:FilePath/Chole%20bhature.jpg"),
        ("Pav Bhaji", "Street Food", "Mumbai-style mashed vegetable bhaji served with butter toasted pav.", 199.0, "Vegetarian", True, "Street Food", "https://commons.wikimedia.org/wiki/Special:FilePath/Pav%20Bhaji.JPG"),
        ("Gulab Jamun", "Desserts", "Warm milk-solid dumplings soaked in cardamom sugar syrup.", 119.0, "Vegetarian", True, "Dessert", "https://commons.wikimedia.org/wiki/Special:FilePath/Gulab%20jamun.jpg"),
        ("Rasmalai", "Desserts", "Soft chhena patties soaked in saffron milk and topped with pistachio.", 149.0, "Vegetarian", False, "Dessert", "https://commons.wikimedia.org/wiki/Special:FilePath/Ras%20Malai.jpg"),
        ("Jalebi", "Desserts", "Crispy spiral sweets dipped in saffron sugar syrup.", 99.0, "Vegetarian", True, "Sweet", "https://commons.wikimedia.org/wiki/Special:FilePath/Jalebi.jpg"),
        ("Masala Chaas", "Drinks", "Chilled buttermilk with roasted cumin, mint, and black salt.", 79.0, "Vegetarian", True, "Drink", "https://commons.wikimedia.org/wiki/Special:FilePath/Masala%20Chaas.JPG"),
        ("Sweet Lassi", "Drinks", "Thick Punjabi-style curd drink with cardamom and cream.", 129.0, "Vegetarian", False, "Drink", "https://commons.wikimedia.org/wiki/Special:FilePath/Sweet%20Lassi.jpg"),
        ("Mango Lassi", "Drinks", "Creamy mango and curd drink finished with cardamom.", 149.0, "Vegetarian", True, "Drink", "https://commons.wikimedia.org/wiki/Special:FilePath/Mango%20Lassi.jpg"),
        ("Idli Sambar", "South Indian", "Soft steamed idlis served with hot sambar and coconut chutney.", 159.0, "Vegetarian", True, "Breakfast", "https://commons.wikimedia.org/wiki/Special:FilePath/Idli%20sambar.JPG"),
        ("Vada Pav", "Street Food", "Mumbai-style potato vada served inside pav with chutney and fried chilli.", 89.0, "Vegetarian", True, "Street Food", "https://commons.wikimedia.org/wiki/Special:FilePath/Vada%20pav.JPG"),
        ("Aloo Paratha", "North Indian", "Whole wheat paratha stuffed with spiced potato, served with curd and pickle.", 169.0, "Vegetarian", False, "Breakfast", "https://commons.wikimedia.org/wiki/Special:FilePath/Aaloo%20Paratha.JPG"),
        ("Palak Paneer", "Mains", "Paneer cubes cooked in a smooth spinach gravy with garlic and spices.", 329.0, "Vegetarian", True, "Healthy", "https://commons.wikimedia.org/wiki/Special:FilePath/Palak%20Paneer.JPG"),
        ("Malai Kofta", "Mains", "Soft paneer and potato koftas served in a creamy cashew gravy.", 359.0, "Vegetarian", True, "Rich", "https://commons.wikimedia.org/wiki/Special:FilePath/Malai%20kofta.jpg"),
        ("Chicken Tikka", "Starters", "Boneless chicken pieces marinated with spices and grilled till smoky.", 329.0, "Non-Veg", True, "Tandoori", "https://commons.wikimedia.org/wiki/Special:FilePath/Chicken%20Tikka.jpg"),
        ("Kadai Paneer", "Mains", "Paneer cooked with capsicum, onion, tomato, and kadai masala.", 339.0, "Vegetarian", False, "Spicy", "https://commons.wikimedia.org/wiki/Special:FilePath/Kadai%20paneer.jpg"),
        ("Mutton Rogan Josh", "Mains", "Kashmiri-style mutton curry with aromatic spices and rich gravy.", 549.0, "Non-Veg", True, "Premium", "https://commons.wikimedia.org/wiki/Special:FilePath/Rogan%20josh.jpg"),
        ("Kheer", "Desserts", "Slow-cooked rice pudding with milk, cardamom, and dry fruits.", 129.0, "Vegetarian", False, "Sweet", "https://commons.wikimedia.org/wiki/Special:FilePath/Kheer.jpg"),
        ("Kulfi", "Desserts", "Traditional Indian frozen dessert made with thickened milk and pistachio.", 139.0, "Vegetarian", True, "Dessert", "https://commons.wikimedia.org/wiki/Special:FilePath/Kulfi.jpg"),
    ]
    dishes = [
        (name, category, description, price, diet, featured, badge, image)
        for name, category, description, price, diet, featured, badge, image in dishes
    ]
    image_overrides = {
        "Rasmalai": "https://commons.wikimedia.org/wiki/Special:FilePath/Rasmalai%20%2843245%29.jpg",
        "Masala Chaas": "https://commons.wikimedia.org/wiki/Special:FilePath/Masala%20chaas.JPG",
        "Sweet Lassi": "https://commons.wikimedia.org/wiki/Special:FilePath/Sweet%20Lassi.JPG",
        "Mutton Rogan Josh": "https://commons.wikimedia.org/wiki/Special:FilePath/Mutton%20rogan%20josh.jpg",
        "Veg Biryani": "https://commons.wikimedia.org/wiki/Special:FilePath/Indian%20Veg%20Biryani.jpg",
        "Chicken 65": "https://commons.wikimedia.org/wiki/Special:FilePath/Chicken%2065%20%28Dish%29.jpg",
        "Hara Bhara Kebab": "https://commons.wikimedia.org/wiki/Special:FilePath/Hara%20bhara%20kabab.JPG",
        "Masala Dosa": "https://commons.wikimedia.org/wiki/Special:FilePath/Masala%20dosa%2001.jpg",
    }
    dishes = [
        (name, category, description, price, diet, featured, badge, image_overrides.get(name, image))
        for name, category, description, price, diet, featured, badge, image in dishes
    ]

    if MenuItem.query.count() == 0:
        for name, category, description, price, diet, featured, badge, image in dishes:
            db.session.add(MenuItem(name=name, category=category, description=description, price=price, diet=diet, featured=featured, badge=badge, image=image))
    else:
        # Keep existing demo rows updated after code changes.
        for name, category, description, price, diet, featured, badge, image in dishes:
            item = MenuItem.query.filter_by(name=name).first()
            if item:
                item.category = category
                item.description = description
                item.price = price
                item.diet = diet
                item.featured = featured
                item.badge = badge
                item.image = image
            else:
                db.session.add(MenuItem(name=name, category=category, description=description, price=price, diet=diet, featured=featured, badge=badge, image=image))

    if Offer.query.count() == 0:
        db.session.add_all([
            Offer(title="Early Dinner Offer", description="Book a table before 7 PM and get 15% off on food.", code="DINNER15", discount="15%"),
            Offer(title="Birthday Offer", description="Get one free dessert for birthday table bookings.", code="BIRTHDAY", discount="Free dessert"),
            Offer(title="Family Combo", description="Order any two main dishes and get one Masala Chaas free.", code="FAMILY", discount="Free drink"),
        ])

    if Review.query.count() == 0:
        db.session.add_all([
            Review(name="Maya Chen", rating=5, message="The AI concierge handled allergies, booking, and dish suggestions faster than a phone call."),
            Review(name="Arjun Mehta", rating=5, message="Premium atmosphere, beautiful menu, and the order tracker felt genuinely useful."),
            Review(name="Nora Lee", rating=4, message="The vegan recommendation was spot on. The interface feels like a fine-dining control room."),
        ])

    if Reservation.query.count() == 0:
        db.session.add_all([
            Reservation(name="Maya Chen", email="maya@example.com", phone="+1 555 0148", guests=4, date="2026-05-12", time="19:00", note="Window table", status="Confirmed"),
            Reservation(name="Evan Brooks", email="evan@example.com", phone="+1 555 0172", guests=2, date="2026-05-13", time="20:30", note="Anniversary", status="Pending"),
        ])

    if Order.query.count() == 0:
        db.session.add_all([
            Order(tracking_code="SVA-2048", customer_name="Maya Chen", items="Butter Chicken, Garlic Naan, Masala Chaas", status="Preparing", eta="18 minutes", total=578.0),
            Order(tracking_code="SVA-3141", customer_name="Arjun Mehta", items="Masala Dosa, Sweet Lassi", status="Out for delivery", eta="9 minutes", total=308.0),
            Order(tracking_code="SVA-7777", customer_name="Nora Lee", items="Paneer Butter Masala, Veg Biryani, Gulab Jamun", status="Ready for pickup", eta="Now", total=767.0),
        ])
    else:
        code_map = {
            "NDA-2048": "SVA-2048",
            "NDA-3141": "SVA-3141",
            "NDA-7777": "SVA-7777",
            "BBA-2048": "SVA-2048",
            "BBA-3141": "SVA-3141",
            "BBA-7777": "SVA-7777",
        }
        for old_code, new_code in code_map.items():
            order = Order.query.filter_by(tracking_code=old_code).first()
            if order:
                order.tracking_code = new_code

    db.session.commit()


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
