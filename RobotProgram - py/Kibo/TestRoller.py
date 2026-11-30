# Turns the roller 3 times by one cell and prints where the motor stopped.
# Every move should end about 60 degrees further, never going back.
from Robot import Robot, DEGREES_PER_CELL

robot = Robot("00:16:53:82:FA:E4")

for n in range(3):
    start = robot.MotorC.position
    robot.TurnRoller(DEGREES_PER_CELL)
    end = robot.MotorC.position
    print(f"Turn {n + 1}: {start} -> {end} (moved {end - start} degrees)")

robot.MotorC.stop(brake=False)  # release the brake
