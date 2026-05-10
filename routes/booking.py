"""Reservation routes."""

from flask import Blueprint, flash, redirect, render_template, request, url_for

from models import Reservation, db

booking_bp = Blueprint("booking", __name__)


@booking_bp.route("/booking", methods=["GET", "POST"])
def booking():
    """Store table booking requests and show a success toast."""
    if request.method == "POST":
        reservation = Reservation(
            name=request.form["name"],
            email=request.form["email"],
            phone=request.form["phone"],
            guests=int(request.form["guests"]),
            date=request.form["date"],
            time=request.form["time"],
            note=request.form.get("note", ""),
        )
        db.session.add(reservation)
        db.session.commit()
        flash("Reservation received. The AI host has queued your confirmation.", "success")
        return redirect(url_for("booking.booking"))
    return render_template("booking.html", title="Book a Table")
