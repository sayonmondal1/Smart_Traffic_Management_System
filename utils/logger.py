import csv
import os
from datetime import datetime

LOG_FILE = "outputs/logs/speed_log.csv"


def create_log_file():
    """
    Create CSV log file if it does not exist
    """

    os.makedirs("outputs/logs", exist_ok=True)

    if not os.path.exists(LOG_FILE):

        with open(LOG_FILE, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Date",
                "Time",
                "Speed(cm/s)",
                "Status"
            ])


def save_speed_log(speed, status):
    """
    Save speed records to CSV file

    Example:
    save_speed_log(12.5, "OVERSPEED")
    """

    create_log_file()

    now = datetime.now()

    with open(LOG_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            now.strftime("%Y-%m-%d"),
            now.strftime("%H:%M:%S"),
            speed,
            status
        ])

    print(
        f"Log Saved -> "
        f"Speed: {speed} cm/s | "
        f"Status: {status}"
    )


# Test
if __name__ == "__main__":

    save_speed_log(
        12.5,
        "OVERSPEED"
    )
```