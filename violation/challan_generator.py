import csv
from datetime import datetime


def generate_challan(speed):

    now = datetime.now()

    challan_id = now.strftime("%Y%m%d%H%M%S")

    with open(
        "data/challans/challan_records.csv",
        "a",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            challan_id,
            now.strftime("%Y-%m-%d"),
            now.strftime("%H:%M:%S"),
            round(speed, 2),
            500
        ])

    print("Challan Generated")