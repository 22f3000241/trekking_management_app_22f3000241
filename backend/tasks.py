import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from celery_app import celery
from flask import Flask
from extensions import db
from email_service import send_email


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

        # Create HTML report
        with open(filepath, "w", encoding="utf-8") as file:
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

        # Find Admin
        admin = User.query.filter_by(role="admin").first()

        # Send report to Admin
        if admin:
            with open(filepath, "r", encoding="utf-8") as file:
                report_html = file.read()
            send_email(admin.email,"Monthly Trekking Activity Report",report_html,html=True)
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



@celery.task
def send_daily_trek_reminders():

    import sys
    import os
    from datetime import date, timedelta

    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

    if BASE_DIR not in sys.path:
        sys.path.insert(0, BASE_DIR)

    from models import Booking

    app = create_task_app()

    with app.app_context():

        tomorrow = date.today() + timedelta(days=1)

        bookings = Booking.query.all()

        reminders_sent = 0

        for booking in bookings:

            trek = booking.trek
            user = booking.user

            if trek is None or user is None:
                continue

            # Send reminder for treks starting tomorrow
            if trek.start_date == tomorrow and booking.status == "Booked":

                subject = f"Upcoming Trek Reminder - {trek.name}"

                body = f"""
<html>
<body>

<h1>Upcoming Trek Reminder</h1>

<p>Hello {user.name},</p>

<p>This is a reminder about your upcoming trek.</p>

<h2>{trek.name}</h2>

<p><strong>Location:</strong> {trek.location}</p>

<p><strong>Difficulty:</strong> {trek.difficulty}</p>

<p><strong>Duration:</strong> {trek.duration_days} days</p>

<p><strong>Start Date:</strong> {trek.start_date}</p>

<p><strong>End Date:</strong> {trek.end_date}</p>

<p>Please make sure you are prepared for the trek and arrive on time.</p>

<p>Thank you,<br>
Trekking Management Team</p>

</body>
</html>
"""

                send_email(
                    user.email,
                    subject,
                    body,
                    html=True
                )

                reminders_sent += 1

        return f"{reminders_sent} reminder(s) sent"