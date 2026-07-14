from flask import Blueprint, render_template, request, redirect
from flask_login import login_required, current_user
from datetime import datetime

from models import db, Trek, Booking

user = Blueprint("user", __name__)

# Route for user dashboard.
@user.route("/user")
@login_required
def dashboard():

    if current_user.role != "user":
        return "Access Denied"

    search = request.args.get("search")
    difficulty = request.args.get("difficulty")

    treks = Trek.query.filter_by(status="Open")

    if search:
        treks = treks.filter(Trek.location.contains(search))

    if difficulty and difficulty != "All":
        treks = treks.filter_by(difficulty=difficulty)

    treks = treks.all()

    return render_template(
        "user/dashboard.html",
        treks=treks
    )
# Route for booking a trek.
@user.route("/book/<int:id>")
@login_required
def book(id):

    if current_user.role != "user":
        return "Access Denied"

    trek = Trek.query.get(id)

    if trek.status != "Open":
        return "Booking Closed"

    if trek.slots <= 0:
        return "No Slots Available"

    already = Booking.query.filter_by(
        user_id=current_user.id,
        trek_id=id
    ).first()

    if already:
        return "Already Booked"

    booking = Booking(
        booking_date=str(datetime.now().date()),
        status="Booked",
        user_id=current_user.id,
        trek_id=id
    )

    trek.slots -= 1

    db.session.add(booking)
    db.session.commit()

    return redirect("/user")

# USer can see their history of bookings.
@user.route("/history")
@login_required
def history():

    if current_user.role != "user":
        return "Access Denied"

    bookings = Booking.query.filter_by(
        user_id=current_user.id
    ).all()

    return render_template(
        "user/history.html",
        bookings=bookings
    )

