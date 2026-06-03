from gpiozero import DigitalInputDevice
import time

from tracking.speed_estimation import calculate_speed
from violation.overspeed_detection import check_overspeed

ir1 = DigitalInputDevice(17)
ir2 = DigitalInputDevice(27)

while True:

    if ir1.value == 0:

        start_time = time.time()

        print("\nVehicle crossed IR1")

        while ir2.value == 1:
            time.sleep(0.01)

        end_time = time.time()

        time_taken = end_time - start_time

        speed = calculate_speed(time_taken)

        print(f"Speed: {speed:.2f} cm/s")

        if check_overspeed(speed):
            print("OVERSPEED VIOLATION")
        else:
            print("Speed Normal")

        while ir1.value == 0 or ir2.value == 0:
            time.sleep(0.01)
            time.sleep(0.01)