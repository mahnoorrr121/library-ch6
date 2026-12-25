"""Celery task: calculate a late return fine in the background.
The broker is a local SQLite file, so no extra server is needed.
The original code uses RabbitMQ: broker="amqp://guest@localhost//" """
from celery import Celery

app = Celery("tasks", broker="sqla+sqlite:///broker.db")

@app.task
def fine(days_late, rate=10):
    total = days_late * rate
    print(f"Fine for {days_late} days: Rs {total}")
    return total
