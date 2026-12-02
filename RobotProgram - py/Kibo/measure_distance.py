# Prints what the ultrasonic sensor sees, twice a second.
# Use it to find FULL_BOWL_CM: measure an empty bowl, then a full one.
# Stop with Ctrl+C - it then prints min / max / average.
import ev3_dc as ev3
import time

MAC_ADDRESS = "00:16:53:82:FA:E4"

with ev3.EV3(protocol=ev3.BLUETOOTH, host=MAC_ADDRESS) as brick:
    sensor = ev3.Ultrasonic(ev3.PORT_1, ev3_obj=brick)
    print("Connected. Measuring... (Ctrl+C to stop)")

    readings = []
    try:
        while True:
            distance = sensor.distance
            if distance is None:
                print("sees nothing")
            else:
                distanceInCm = distance * 100
                readings.append(distanceInCm)
                print(f"{distanceInCm:6.1f} cm")
            time.sleep(0.5)
    except KeyboardInterrupt:
        pass

    if readings:
        average = sum(readings) / len(readings)
        print()
        print(f"Readings: {len(readings)}")
        print(f"Min:      {min(readings):.1f} cm")
        print(f"Max:      {max(readings):.1f} cm")
        print(f"Average:  {average:.1f} cm")
        print(f"Jumps by: {max(readings) - min(readings):.1f} cm")
