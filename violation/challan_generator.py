import csv
import os
from datetime import datetime

CHALLAN_FILE = "data/challans/challan_records.csv"

FINE_AMOUNT = 500


def create_challan_file():
    """
    Create challan CSV file if it does not exist
    """

    os.makedirs("data/challans", exist_ok=True)

    if not os.path.exists(CHALLAN_FILE):

        with open(CHALLAN_FILE, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Challan_ID",
                "Date",
                "Time",
                "Speed(cm/s)",
                "Fine(Rs)"
            ])


def generate_challan(speed):
    """
    Generate challan for overspeed violation
    """

    create_challan_file()

    now = datetime.now()

    challan_id = now.strftime("%Y%m%d%H%M%S")

    with open(CHALLAN_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            challan_id,
            now.strftime("%Y-%m-%d"),
            now.strftime("%H:%M:%S"),
            speed,
            FINE_AMOUNT
        ])

    print("\n==============================")
    print(" CHALLAN GENERATED ")
    print("==============================")
    print(f"Challan ID : {challan_id}")
    print(f"Speed      : {speed} cm/s")
    print(f"Fine       : Rs {FINE_AMOUNT}")
    print("==============================\n")


# Test
if __name__ == "__main__":

    generate_challan(15.5)
```