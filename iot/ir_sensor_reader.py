from gpiozero import DigitalInputDevice
import time

# IR Sensors
ir1 = DigitalInputDevice(17)
ir2 = DigitalInputDevice(27)

DISTANCE_CM = 20  # Distance between IR1 and IR2

while True:

    # Vehicle reaches IR1
    if ir1.value == 0:

        start_time = time.time()

        print("\nVehicle detected at IR1")

        # Wait until vehicle reaches IR2
        while ir2.value == 1:
            time.sleep(0.01)

        end_time = time.time()

        time_taken = end_time - start_time

        print(f"Time Taken: {time_taken:.2f} sec")

        # Calculate speed
        speed = DISTANCE_CM / time_taken

        print(f"Speed: {speed:.2f} cm/s")

        # Overspeed Check
        SPEED_LIMIT = 10

        if speed > SPEED_LIMIT:
            print("OVERSPEED VIOLATION")
        else:
            print("Speed Normal")

        # Wait until vehicle leaves both sensors
        while ir1.value == 0 or ir2.value == 0:
            time.sleep(0.01)