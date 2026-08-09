from celery import Celery
from celery.schedules import crontab

celery = Celery(
    "trekking_app",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0",
    include=["tasks"]
)

'''
celery.conf.beat_schedule = {
    "monthly-report": {
        "task": "tasks.generate_monthly_report",
        "schedule": 60.0,
    },
}

'''
celery.conf.beat_schedule = {

    # Dailyreminder
    "daily-trek-reminders": {
        "task": "tasks.send_daily_trek_reminders",
        "schedule": crontab(hour=8, minute=0),
    },
    # Monthlyreport
    "monthly-report": {
        "task": "tasks.generate_monthly_report",
        "schedule": crontab(
            day_of_month=1,
            hour=0,
            minute=0
        ),
    },
}
#crontab(hour=8, minute=0)