import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from celery_app import celery
from flask import Flask
from extensions import db


def create_task_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///management_app.sqlite3"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    db.init_app(app)
    return app


@celery.task
def generate_monthly_report():
    if BASE_DIR not in sys.path:
        sys.path.insert(0, BASE_DIR)

    from models import Booking, Trek, User

    app = create_task_app()

    with app.app_context():
        total_treks = Trek.query.count()
        total_users = User.query.filter_by(role="trekker").count()
        total_bookings = Booking.query.count()

        bookings = Booking.query.all()

        trek_counts = {}

        for booking in bookings:
            trek_name = booking.trek.name
            trek_counts[trek_name] = trek_counts.get(trek_name, 0) + 1

        popular_trek = "No bookings yet"

        if trek_counts:
            popular_trek = max(trek_counts, key=trek_counts.get)

        report_folder = os.path.join(BASE_DIR, "reports")
        os.makedirs(report_folder, exist_ok=True)

        filename = "monthly_activity_report.html"
        filepath = os.path.join(report_folder, filename)

        with open(filepath, "w") as file:
            file.write(f"""
<html>
<head>
    <title>Monthly Trekking Activity Report</title>
</head>

<body>

    <h1>Monthly Trekking Activity Report</h1>

    <h2>Statistics</h2>

    <p>Total Treks: {total_treks}</p>

    <p>Total Trekker Users: {total_users}</p>

    <p>Total Bookings: {total_bookings}</p>

    <h2>Popular Trek</h2>

    <p>{popular_trek}</p>

</body>
</html>
""")

        return filename



@celery.task
def export_booking_history(user_id):

    import sys
    import os

    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

    if BASE_DIR not in sys.path:
        sys.path.insert(0, BASE_DIR)

    from models import Booking

    app = create_task_app()

    with app.app_context():

        bookings = Booking.query.filter_by(user_id=user_id).all()

        export_folder = os.path.join(BASE_DIR, "exports")
        os.makedirs(export_folder, exist_ok=True)

        filename = f"booking_history_{user_id}.csv"
        filepath = os.path.join(export_folder, filename)

        with open(filepath, "w", newline="", encoding="utf-8") as file:

            file.write("Booking ID,Trek,Location,Booking Date,Status\n")

            for booking in bookings:
                file.write(
                    f"{booking.id},"
                    f"{booking.trek.name},"
                    f"{booking.trek.location},"
                    f"{booking.booking_date.strftime('%Y-%m-%d')},"
                    f"{booking.status}\n"
                )

        return filename