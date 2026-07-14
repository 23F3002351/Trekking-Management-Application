from flask import Blueprint, render_template
from flask_login import login_required, current_user

from models import User, Trek, Booking

admin = Blueprint("admin", __name__)

from flask import request, redirect
from models import db

# This is our admin dashboard.

@admin.route("/admin")
@login_required
def dashboard():

    if current_user.role != "admin":
        return "Access Denied"

    total_users = User.query.filter_by(role="user").count()

    total_staff = User.query.filter_by(role="staff").count()

    total_treks = Trek.query.count()

    total_bookings = Booking.query.count()

    return render_template(
        "admin/dashboard.html",
        total_users=total_users,
        total_staff=total_staff,
        total_treks=total_treks,
        total_bookings=total_bookings
    )

# From here we can add the treks if we are an admin else we wont.

@admin.route("/add_trek", methods=["GET", "POST"])
@login_required
def add_trek():

    if current_user.role != "admin":
        return "Access Denied"

    if request.method == "POST":

        trek = Trek(

            name=request.form["name"],

            location=request.form["location"],

            difficulty=request.form["difficulty"],

            duration=request.form["duration"],

            slots=request.form["slots"],

            start_date=request.form["start_date"],

            end_date=request.form["end_date"],

            status="Open"

        )

        db.session.add(trek)

        db.session.commit()

        return redirect("/admin")

    return render_template("admin/add_trek.html")

# This route is to view all the treks .

@admin.route("/treks")
@login_required
def view_treks():

    if current_user.role != "admin":
        return "Access Denied"

    search = request.args.get("search")

    if search:
        treks = Trek.query.filter(Trek.name.contains(search)).all()
    else:
        treks = Trek.query.all()

    return render_template(
        "admin/treks.html",
        treks=treks
    )


# This route is to edit the treks only admin can edit the treks and no one else.

@admin.route("/edit_trek/<int:id>", methods=["GET", "POST"])
@login_required
def edit_trek(id):

    if current_user.role != "admin":
        return "Access Denied"

    trek = Trek.query.get_or_404(id)

    if request.method == "POST":

        trek.name = request.form["name"]
        trek.location = request.form["location"]
        trek.difficulty = request.form["difficulty"]
        trek.duration = request.form["duration"]
        trek.slots = request.form["slots"]
        trek.start_date = request.form["start_date"]
        trek.end_date = request.form["end_date"]
        trek.status = request.form["status"]

        db.session.commit()

        return redirect("/treks")


    return render_template(
        "admin/edit_trek.html",
        trek=trek
    )


#This is to delete the trek only admin can do that .

@admin.route("/delete_trek/<int:id>")
@login_required
def delete_trek(id):

    if current_user.role != "admin":
        return "Access Denied"

    trek = Trek.query.get_or_404(id)

    db.session.delete(trek)

    db.session.commit()

    return redirect("/treks")

# we can view all the users this route.

@admin.route("/users")
@login_required
def users():

    if current_user.role != "admin":
        return "Access Denied"

    users = User.query.filter_by(role="user").all()

    return render_template(
        "admin/users.html",
        users=users
    )
# Using this route we can view all the staff members.

@admin.route("/staffs")
@login_required
def staffs():

    if current_user.role != "admin":
        return "Access Denied"

    staffs = User.query.filter_by(role="staff").all()

    return render_template(
        "admin/staffs.html",
        staffs=staffs
    )

# Here we can approve the staff members using this route.

@admin.route("/approve_staff/<int:id>")
@login_required
def approve_staff(id):

    if current_user.role != "admin":
        return "Access Denied"

    staff = User.query.get(id)

    staff.status = "Approved"

    db.session.commit()

    return redirect("/staffs")

# here we can blacklist the User or Staff 
@admin.route("/blacklist/<int:id>")
@login_required
def blacklist(id):

    if current_user.role != "admin":
        return "Access Denied"

    person = User.query.get(id)

    person.status = "Blacklisted"

    db.session.commit()

    return redirect(request.referrer)

# We can assign a staff to a trek using this route. 

@admin.route("/assign_staff/<int:id>", methods=["GET", "POST"])
@login_required
def assign_staff(id):

    if current_user.role != "admin":
        return "Access Denied"

    trek = Trek.query.get(id)

    staffs = User.query.filter_by(
        role="staff",
        status="Approved"
    ).all()

    if request.method == "POST":

        trek.staff_id = request.form["staff"]

        db.session.commit()

        return redirect("/treks")

    return render_template(
        "admin/assign_staff.html",
        trek=trek,
        staffs=staffs
    )

# We can take a look at overall bookings by using this route.

@admin.route("/bookings")
@login_required
def bookings():

    if current_user.role != "admin":
        return "Access Denied"

    bookings = Booking.query.all()

    return render_template(
        "admin/bookings.html",
        bookings=bookings
    )
@admin.route("/unblacklist/<int:id>")
@login_required
def unblacklist(id):

    if current_user.role != "admin":
        return "Access Denied"

    person = User.query.get_or_404(id)

    person.status = "Approved"

    db.session.commit()

    if person.role == "staff":
        return redirect("/staffs")

    return redirect("/users")