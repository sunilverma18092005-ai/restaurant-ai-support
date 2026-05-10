"""Authentication routes for signup, login, logout, and forgot password UI."""

from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_user, logout_user

from models import User, db

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    """Log in a customer or admin."""
    if current_user.is_authenticated:
        return redirect(url_for("admin.dashboard" if current_user.role == "admin" else "menu.home"))

    if request.method == "POST":
        user = User.query.filter_by(email=request.form["email"].strip().lower()).first()
        if user and user.check_password(request.form["password"]):
            login_user(user)
            flash("Welcome back.", "success")
            return redirect(url_for("admin.dashboard" if user.role == "admin" else "menu.home"))
        flash("Invalid email or password.", "danger")

    return render_template("login.html", title="Login")


@auth_bp.route("/signup", methods=["GET", "POST"])
def signup():
    """Create a customer account."""
    if request.method == "POST":
        email = request.form["email"].strip().lower()
        if User.query.filter_by(email=email).first():
            flash("That email is already registered.", "danger")
            return redirect(url_for("auth.signup"))

        user = User(name=request.form["name"].strip(), email=email, role="customer")
        user.set_password(request.form["password"])
        db.session.add(user)
        db.session.commit()
        flash("Account created. You can log in now.", "success")
        return redirect(url_for("auth.login"))

    return render_template("signup.html", title="Signup")


@auth_bp.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():
    """Demo forgot password screen with a friendly confirmation."""
    if request.method == "POST":
        flash("Password reset UI sent. Connect Flask-Mail for real email delivery.", "info")
        return redirect(url_for("auth.login"))
    return render_template("forgot_password.html", title="Forgot Password")


@auth_bp.route("/logout")
def logout():
    """Clear the active session."""
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("menu.home"))
