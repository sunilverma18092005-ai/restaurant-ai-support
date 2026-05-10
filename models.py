"""Database models for users, reservations, menu, orders, reviews, and offers."""

from datetime import datetime

from flask_login import UserMixin
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import check_password_hash, generate_password_hash

db = SQLAlchemy()


class User(UserMixin, db.Model):
    """Customer or admin account used for authentication."""

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(180), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(30), default="customer", nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class Admin(db.Model):
    """Extra admin profile information."""

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    department = db.Column(db.String(80), default="Operations")


class Reservation(db.Model):
    """Table booking request from a customer."""

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(180), nullable=False)
    phone = db.Column(db.String(40), nullable=False)
    guests = db.Column(db.Integer, nullable=False)
    date = db.Column(db.String(20), nullable=False)
    time = db.Column(db.String(20), nullable=False)
    note = db.Column(db.Text)
    status = db.Column(db.String(40), default="Pending")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class MenuItem(db.Model):
    """Restaurant dish or drink shown on the menu."""

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(160), nullable=False)
    category = db.Column(db.String(80), nullable=False)
    description = db.Column(db.Text, nullable=False)
    price = db.Column(db.Float, nullable=False)
    diet = db.Column(db.String(80), default="Vegetarian")
    badge = db.Column(db.String(80), default="Popular")
    image = db.Column(db.String(255), default="")
    featured = db.Column(db.Boolean, default=False)
    available = db.Column(db.Boolean, default=True)


class Order(db.Model):
    """Order tracking row for the customer order tracker and admin panel."""

    id = db.Column(db.Integer, primary_key=True)
    tracking_code = db.Column(db.String(40), unique=True, nullable=False)
    customer_name = db.Column(db.String(120), nullable=False)
    items = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(80), nullable=False)
    eta = db.Column(db.String(40), nullable=False)
    total = db.Column(db.Float, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Review(db.Model):
    """Customer feedback and star rating."""

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    rating = db.Column(db.Integer, nullable=False)
    message = db.Column(db.Text, nullable=False)
    approved = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Offer(db.Model):
    """Promotional offer displayed on the home and menu pages."""

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(140), nullable=False)
    description = db.Column(db.Text, nullable=False)
    code = db.Column(db.String(40), nullable=False)
    discount = db.Column(db.String(80), nullable=False)
    active = db.Column(db.Boolean, default=True)


class ContactMessage(db.Model):
    """Support form submission from the contact page."""

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(180), nullable=False)
    subject = db.Column(db.String(160), nullable=False)
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
