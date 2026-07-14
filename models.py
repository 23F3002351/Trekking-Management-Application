from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

db = SQLAlchemy()


class User(UserMixin, db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    email = db.Column(db.String(100), unique=True, nullable=False)

    password = db.Column(db.String(100), nullable=False)

    phone = db.Column(db.String(20))

    role = db.Column(db.String(20), nullable=False)

    status = db.Column(db.String(20), default="Pending")

    bookings = db.relationship("Booking", backref="user", lazy=True)

    def __repr__(self):
        return self.name
    
class Trek(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    location = db.Column(db.String(100), nullable=False)

    difficulty = db.Column(db.String(30))

    duration = db.Column(db.Integer)

    slots = db.Column(db.Integer)

    start_date = db.Column(db.String(30))

    end_date = db.Column(db.String(30))

    status = db.Column(db.String(30))

    staff_id = db.Column(db.Integer, db.ForeignKey("user.id"))

    bookings = db.relationship("Booking", backref="trek", lazy=True)

    def __repr__(self):
        return self.name
    
class Booking(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    booking_date = db.Column(db.String(30))

    status = db.Column(db.String(30))

    user_id = db.Column(db.Integer, db.ForeignKey("user.id"))

    trek_id = db.Column(db.Integer, db.ForeignKey("trek.id"))

    def __repr__(self):
        return str(self.id)
    
