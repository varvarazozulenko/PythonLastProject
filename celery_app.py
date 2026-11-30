from celery import Celery
import time
import os

CELERY_BROKER = os.getenv("CELERY_BROKER", "redis://localhost:6379/0")

celery_app = Celery(
    "tasks",
    broker= CELERY_BROKER,
    backend=CELERY_BROKER
)

@celery_app.task
def send_welcome_email(email):
    time.sleep(10) #синхронная задержка
    print(f"Письмо отправили на {email}")
    return {
        "result":"ok"
    }