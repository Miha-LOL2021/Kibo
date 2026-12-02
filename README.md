# Kibo

Automatic pet feeder made from LEGO EV3. School robotics project.

You open a web page on the computer, press a button, and the robot gives food to the bowl.
There is an ultrasonic sensor above the bowl, so if the bowl is already full the robot stops and doesn't add more.

## How it works

The EV3 is connected to the computer by Bluetooth. A Python server (Flask) runs on the computer.
The site sends a command to the server, the server puts it in a queue, and a separate thread takes commands from the queue and controls the robot one by one.

Food is in a container with a roller. Every turn of the roller drops one portion.

## Files

- `server.py` - the site
- `robot_controller.py` - the queue and the thread that talks to the robot
- `robot.py` - motors and sensor
- `measure_distance.py` - prints what the sensor sees (for calibration)
- `test_roller.py` - turns the roller 3 times to check it

## Running

```
cd "RobotProgram - py"
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python Kibo\server.py
```

Then open http://127.0.0.1:5000

## Not done yet

- feeding schedule
- choosing the amount of food on the site
- water
