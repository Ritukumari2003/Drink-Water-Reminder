import time
from plyer import notification

while True:
    print("Please sip some water")

    notification.notify(
        title="Water Reminder 💧",
        message="Please drink some water!!",
        timeout=5
    )

    time.sleep(3)
