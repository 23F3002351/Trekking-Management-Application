from flask import Blueprint, render_template, request, redirect
from flask_login import login_required, current_user

from models import db, Trek, Booking

staff = Blueprint("staff", __name__)



# This is our Staff Dashboard.

@staff.route("/staff")
@login_required
def dashboard():

    if current_user.role != "staff":
        return "Access Denied"

    treks = Trek.query.filter_by(
        staff_id=current_user.id
    ).all()

    return render_template(
        "staff/dashboard.html",
        treks=treks
    )


# This is update the trek.
# Staff can update only assigned trek

@staff.route("/update_trek/<int:id>", methods=["GET", "POST"])
@login_required
def update_trek(id):

    if current_user.role != "staff":
        return "Access Denied"

    trek = Trek.query.get(id)

    if trek.staff_id != current_user.id:
        return "Access Denied"

    if request.method == "POST":

        trek.slots = request.form["slots"]

        trek.status = request.form["status"]

        db.session.commit()

        return redirect("/staff")

    return render_template(
        "staff/update_trek.html",
        trek=trek
    )



# This is too see the participants.

@staff.route("/participants/<int:id>")
@login_required
def participants(id):

    if current_user.role != "staff":
        return "Access Denied"

    trek = Trek.query.get(id)

    if trek.staff_id != current_user.id:
        return "Access Denied"

    bookings = Booking.query.filter_by(
        trek_id=id
    ).all()

    return render_template(
        "staff/participants.html",
        bookings=bookings,
        trek=trek
    )