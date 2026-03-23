from plyer import notification
import time
import os

INTERVAL_MINUTES = 30
REMINDER_COUNT = 0

if __name__ == '__main__':
    icon_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "back.ico")

    print(f"Water Reminder started. Reminding every {INTERVAL_MINUTES} minutes.")

    while True:
        REMINDER_COUNT += 1
        notification.notify(
            title="Stay Hydrated! 💧",
            message=(
                f"Reminder #{REMINDER_COUNT}: Drink some water!\n"
                "The U.S. National Academies recommends 15.5 cups (3.7L) per day for men "
                "and 11.5 cups (2.7L) per day for women."
            ),
            app_icon=icon_path if os.path.exists(icon_path) else None,
            timeout=10
        )
        print(f"[Reminder #{REMINDER_COUNT}] Notification sent at {time.strftime('%H:%M:%S')}")
        time.sleep(INTERVAL_MINUTES * 60)
