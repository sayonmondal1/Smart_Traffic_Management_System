from gpiozero import DigitalInputDevice
import time

from utils.logger import save_speed_log
from violation.challan_generator import generate_challan

# ==============================
# CONFIGURATION
# ==============================

IR1_PIN = 17      # Start Sensor
IR2_PIN = 27      # Speed Sensor
IR3_PIN = 22      # Zebra Crossing Sensor

DISTANCE_CM = 20
SPEED_LIMIT = 10

# ==============================
# IR SENSOR SETUP
# ==============================

ir1 = DigitalInputDevice(IR1_PIN)
ir2 = DigitalInputDevice(IR2_PIN)
ir3 = DigitalInputDevice(IR3_PIN)

print("===================================")
print(" SMART TRAFFIC MANAGEMENT SYSTEM")
print(" Speed + Zebra Crossing Module")
print("===================================")

while True:

    try:

        # Vehicle reaches IR1
        if ir1.value == 0:

            start_time = time.time()

            print("\nVehicle detected at IR1")

            # Wait for IR2
            while ir2.value == 1:
                time.sleep(0.01)

            end_time = time.time()

            time_taken = end_time - start_time

            if time_taken <= 0:
                continue

            # Speed Calculation
            speed = DISTANCE_CM / time_taken

            print(f"Time Taken : {time_taken:.2f} sec")
            print(f"Speed      : {speed:.2f} cm/s")

            # Overspeed Check
            if speed > SPEED_LIMIT:

                print("OVERSPEED DETECTED")

                save_speed_log(
                    round(speed, 2),
                    "OVERSPEED"
                )

                # Wait for Zebra Crossing
                print("Waiting for Zebra Crossing...")

                while ir3.value == 1:
                    time.sleep(0.01)

                print("Vehicle Entered Zebra Crossing")

                print("ZEBRA CROSSING VIOLATION")

                generate_challan(
                    round(speed, 2)
                )

            else:

                print("Speed Normal")

                save_speed_log(
                    round(speed, 2),
                    "NORMAL"
                )

            # Wait until vehicle leaves sensors
            while (
                ir1.value == 0
                or ir2.value == 0
                or ir3.value == 0
            ):
                time.sleep(0.01)

            print("Vehicle Passed Successfully")

    except KeyboardInterrupt:

        print("\nSystem Stopped")
        break

    except Exception as e:

        print(f"\nError: {e}")
        time.sleep(1)