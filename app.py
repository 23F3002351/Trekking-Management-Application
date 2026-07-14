from flask import Flask, render_template
from flask_login import LoginManager

from config import Config
from models import db, User, Trek


app = Flask(__name__)
app.config.from_object(Config)


db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "auth.login"


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


from routes.auth import auth
from routes.admin import admin

from routes.user import user
from routes.staff import staff

app.register_blueprint(auth)
app.register_blueprint(admin)
app.register_blueprint(user)
app.register_blueprint(staff)


@app.route("/")
def home():
    return render_template("index.html")



# Creating a dashboard and giving admin details.

with app.app_context():

    db.create_all()

    admin = User.query.filter_by(email="admin@gmail.com").first()

    if not admin:

        admin = User(
            name="Admin",
            email="admin@gmail.com",
            password="admin123",
            phone="9999999999",
            role="admin",
            status="Approved"
        )

        db.session.add(admin)
        db.session.commit()

# Here we are creating a few sample treks.
    if Trek.query.count() == 0:

        treks = [

            Trek(
                name="Triund Trek",
                location="Himachal Pradesh",
                difficulty="Easy",
                duration=2,
                slots=20,
                start_date="2025-08-10",
                end_date="2025-08-12",
                status="Open"
            ),

            Trek(
                name="Kedarkantha Trek",
                location="Uttarakhand",
                difficulty="Moderate",
                duration=6,
                slots=15,
                start_date="2025-09-05",
                end_date="2025-09-11",
                status="Open"
            ),

            Trek(
                name="Hampta Pass Trek",
                location="Himachal Pradesh",
                difficulty="Hard",
                duration=5,
                slots=12,
                start_date="2025-09-20",
                end_date="2025-09-25",
                status="Open"
            ),

            Trek(
                name="Valley of Flowers",
                location="Uttarakhand",
                difficulty="Easy",
                duration=4,
                slots=25,
                start_date="2025-08-15",
                end_date="2025-08-19",
                status="Open"
            ),

            Trek(
                name="Rajmachi Trek",
                location="Maharashtra",
                difficulty="Easy",
                duration=2,
                slots=30,
                start_date="2025-08-30",
                end_date="2025-09-01",
                status="Open"
            ),

            Trek(
                name="Sandakphu Trek",
                location="West Bengal",
                difficulty="Moderate",
                duration=7,
                slots=18,
                start_date="2025-10-01",
                end_date="2025-10-08",
                status="Open"
            )

        ]

        db.session.add_all(treks)
        db.session.commit()

if __name__ == "__main__": app.run(debug=True)