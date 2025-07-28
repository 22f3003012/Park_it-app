from celery import Celery

celery = Celery(
    'tasks',
    broker='redis://localhost:6379/0',
)

celery.conf.update(
    timezone='Asia/Kolkata',
    enable_utc=False,
)

from app import app
import time
from mail import send_email
from controllers.models import User

@celery.task()
def example_task():
    # with app.app_context():
        time.sleep(20)

        print("Task completed!")
        # return "Task completed!"


@celery.task()
def generate_csv():
    data = [
        {"id": 1, "name": "John Doe"},
        {"id": 2, "name": "Jane Smith"},
        {"id": 3, "name": "Alice Johnson"},
        {"id": 4, "name": "Bob Brown"},
    ]

    csv_content = "id,name\n"
    for row in data:
        csv_content += f"{row['id']},{row['name']}\n"

    with open('data.csv', 'w') as f:
        f.write(csv_content)

    print("CSV file generated successfully!")

    send_email('user1@gmail.com', 'CSV Generation Complete', 'The CSV file has been generated successfully.')


@celery.task()
def send_daily_reminder():
    with app.app_context():
        subject = "Daily Reminder"
        body = "This is your daily reminder to check the application."
        users = User.query.all()
        for user in users:
            send_email(user.email, subject, body)

        return "Daily reminder emails sent!"


from celery.schedules import crontab
from datetime import timedelta

celery.conf.beat_schedule = {
    'send-daily-reminder': {
        'task': 'celery_app.send_daily_reminder',
        # 'schedule': crontab(hour=9, minute=0),  # Every day at 9:00 AM
        'schedule': timedelta(minutes=3),  # Every day
    },
}