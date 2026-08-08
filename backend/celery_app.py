from celery import Celery
from celery.schedules import crontab

celery = Celery("trekking_app", broker="redis://localhost:6379/0", backend="redis://localhost:6379/0", include=["tasks"])

celery.conf.beat_schedule = {
    "monthly-report": {"task": "tasks.generate_monthly_report","schedule": crontab(day_of_month=1, hour=0, minute=0),
    },
}