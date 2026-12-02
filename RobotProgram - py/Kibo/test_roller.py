# Turns the roller 3 times by one cell and prints where the motor stopped.
# Every move should end DEGREES_PER_CELL degrees further, never going back.
from robot import Robot, DEGREES_PER_CELL

robot = Robot("00:16:53:82:FA:E4")

for n in range(3):
    start = robot.roller_motor.position
    robot.turn_roller(DEGREES_PER_CELL)
    end = robot.roller_motor.position
    print(f"Turn {n + 1}: {start} -> {end} (moved {end - start} degrees)")

robot.roller_motor.stop(brake=False)  # release the brake
