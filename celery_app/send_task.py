from tasks import fine

for days in (2, 5, 9):
    fine.delay(days)
    print(f"Task sent: {days} days late")
