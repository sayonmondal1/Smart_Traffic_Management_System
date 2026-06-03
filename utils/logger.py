import csv
from datetime import datetime


def save_speed_log(speed, status):

    now = datetime.now()

    with open(
        "outputs/logs/speed_log.csv",
        "a",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            now.strftime("%Y-%m-%d"),
            now.strftime("%H:%M:%S"),
            speed,
            status
        ])