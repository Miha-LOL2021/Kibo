import ev3_dc as ev3
import time

FULL_BOWL_CM = 12
GRAMS_PER_CELL = 10
DEGREES_PER_CELL = 120


class Robot:
    def __init__(self, macAddress):
        self.Robot = ev3.EV3(protocol=ev3.BLUETOOTH, host=macAddress)

        self.MotorC = ev3.Motor(ev3.PORT_C, ev3_obj=self.Robot, speed=25)
        self.MotorD = ev3.Motor(ev3.PORT_D, ev3_obj=self.Robot, speed=100)
        self.MotorC.position = 0  # lets the EV3 itself stop the motor in TurnRoller

        self.Sensor1 = ev3.Ultrasonic(ev3.PORT_1, ev3_obj=self.Robot)

        print("The robot connect")

    def BowlIsFull(self):
        distance = self.Sensor1.distance
        if distance is None:
            return None
        distanceInCm = distance * 100
        return distanceInCm <= FULL_BOWL_CM

    def TurnRoller(self, degrees):
        self.MotorC.start_move_by(degrees, brake=True)
        while self.MotorC.busy:
            time.sleep(0.05)

    def GiveFood(self, gramOfFood):
        portions = round(gramOfFood / GRAMS_PER_CELL)

        for i in range(portions):
            full = self.BowlIsFull()

            if full is None:
                print("Sensor sees nothing - stopping")
                return
            if full:
                print("Bowl is full - gave", i, "of", portions, "portions")
                return

            self.TurnRoller(DEGREES_PER_CELL)
            time.sleep(1)

        print("Gave all", portions, "portions")
