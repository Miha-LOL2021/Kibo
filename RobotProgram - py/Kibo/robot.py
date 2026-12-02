import ev3_dc as ev3
import time

FULL_BOWL_DISTANCE_CM = 12
GRAMS_PER_CELL = 10
DEGREES_PER_CELL = 120  # 360 / 3 cells
count_of_food_in_container_grams = 1000  # TODO: temporary, will be replaced by real tracking later


class Robot:
    def __init__(self, mac_address):
        self.brick = ev3.EV3(protocol=ev3.BLUETOOTH, host=mac_address)

        self.roller_motor = ev3.Motor(ev3.PORT_C, ev3_obj=self.brick, speed=25)
        self.roller_motor.position = 0  # lets the EV3 itself stop the motor in turn_roller

        self.bowl_sensor = ev3.Ultrasonic(ev3.PORT_1, ev3_obj=self.brick)

        print("Robot connected")

    def bowl_is_full(self):
        distance = self.bowl_sensor.distance
        if distance is None:
            return None
        distance_cm = distance * 100
        return distance_cm <= FULL_BOWL_DISTANCE_CM

    def turn_roller(self, degrees):
        self.roller_motor.start_move_by(degrees, brake=True)
        while self.roller_motor.busy:
            time.sleep(0.05)

    def give_food(self, grams):
        if not isinstance(grams, int):
            raise TypeError(f"grams must be an integer, got {grams!r}")

        if grams <= 0:
            raise ValueError(f"grams must be positive, got {grams!r}")

        if 0 < grams < GRAMS_PER_CELL:
            raise ValueError(f"grams must be at least {GRAMS_PER_CELL} (one portion), got {grams!r}")

        if grams > count_of_food_in_container_grams:
            raise ValueError(f"not enough food: requested {grams} g, only {count_of_food_in_container_grams} g left")

        portions = grams // GRAMS_PER_CELL

        for i in range(portions):
            full = self.bowl_is_full()

            if full is None:
                print("Sensor sees nothing - stopping")
                return
            if full:
                print("Bowl is full - gave", i, "of", portions, "portions")
                return

            self.turn_roller(DEGREES_PER_CELL)
            time.sleep(1)

        print("Gave all", portions, "portions")
