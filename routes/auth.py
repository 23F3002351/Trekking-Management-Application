from flask import Blueprint, render_template, request, redirect, flash
from flask_login import (
    login_user,
    logout_user,
    login_required,
    current_user
)

from models import db, User

auth = Blueprint("auth", __name__)


@auth.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        password = request.form["password"]
        role = request.form["role"]

        existing_user = User.query.filter_by(email=email).first()

        if existing_user:

            flash("Email already exists")

            return redirect("/register")

        status = "Approved"

        if role == "staff":
            status = "Pending"

        new_user = User(

            name=name,
            email=email,
            phone=phone,
            password=password,
            role=role,
            status=status

        )

        db.session.add(new_user)
        db.session.commit()

        flash("Registration Successful")

        return redirect("/login")

    return render_template("register.html")


@auth.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email).first()

        if not user:

            flash("User does not exist")

            return redirect("/login")

        if user.password != password:

            flash("Wrong Password")

            return redirect("/login")

        if user.status == "Blacklisted":

            flash("You are blacklisted")

            return redirect("/login")

        if user.role == "staff" and user.status == "Pending":

            flash("Waiting for Admin Approval")

            return redirect("/login")

        login_user(user)

        if user.role == "admin":

            return redirect("/admin")

        elif user.role == "staff":

            return redirect("/staff")

        else:

            return redirect("/user")

    return render_template("login.html")


@auth.route("/logout")
@login_required
def logout():

    logout_user()

    return redirect("/")



@auth.route("/profile", methods=["GET", "POST"])
@login_required
def profile():

    if request.method == "POST":

        email = request.form["email"]

        existing_user = User.query.filter_by(email=email).first()

        if existing_user and existing_user.id != current_user.id:

            flash("Email already exists")

            return redirect("/profile")

        current_user.name = request.form["name"]
        current_user.email = email
        current_user.phone = request.form["phone"]

        db.session.commit()

        flash("Profile Updated Successfully")

        if current_user.role == "admin":

            return redirect("/admin")

        elif current_user.role == "staff":

            return redirect("/staff")

        else:

            return redirect("/user")

    return render_template("profile.html")

