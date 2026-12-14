Kibo

An automatic pet feeder made from LEGO EV3. It's a school robotics project I'm doing with my friend Liad, and it's still in progress. You open a web page on the computer, press Feed, and the robot drops food into the bowl. There is an ultrasonic sensor above the bowl, so if the bowl is already full the robot stops and doesn't add more.

![The robot](docs/robot.png)

This is the robot before the food container is mounted, with one of the older rollers on it. The EV3 brick sits on a LEGO frame, the motor in front of it turns the roller, and the ultrasonic sensor and a second motor are on the right, not attached yet.

Food sits in a container with a roller under it. The roller has three cells, and every time it turns 120 degrees, one cell of food falls out of the container into a tube that goes down to the bowl. One portion is about 10 grams, so one press of Feed (60 grams) means 6 turns.

The roller and the container are not LEGO. We designed them ourselves and printed them on a 3D printer.

![Printed rollers](docs/rollers.png)

These are the three rollers we printed. The hole in the middle of each one is cross-shaped so it sits right on a LEGO axle and turns with it.

We started with the flat roller with three thin blades (in the middle), then tried one with six blades (on the right), and ended up with the rounded one with three cells (on the left).

The rounded one is the one we use now, and it's the best of the three. Its cells are round, so there are no sharp corners where food can get stuck, and a round cell also holds more food than a cell between two thin blades.

![Roller model](docs/roller.png)

This is the model of the rounded roller.

![Container model](docs/container.png)

This is the model of the container. The roller turns inside the round part, and the food falls down the curved tube into the bowl.

The EV3 is connected to the computer over Bluetooth, and all the code runs on the computer, not on the brick. It's Python with the ev3_dc library, which sends commands to the EV3 over Bluetooth, and Flask for the site.

![The site](docs/site.png)

For now the site is just one Feed button. When you press it, the page sends a POST request to /give-food, the server puts a "give food, 60 grams" command into a queue and answers right away. A separate thread takes commands from the queue and runs them on the robot one by one. That way the site doesn't freeze while the roller is turning, and if someone presses Feed a few times, the robot doesn't get two commands at the same time.

server.py is the site. robot_controller.py is the queue and the thread that talks to the robot. If a command fails, it prints the error and moves on to the next one, so one bad command doesn't kill the thread. robot.py is the motor and the sensor. Before every portion it checks the distance to the food in the bowl. If it's 12 cm or less, the bowl is full and it stops. If the sensor doesn't see anything, it also stops, because it's better not to feed than to overfill. It also refuses amounts that aren't a whole number of grams or are smaller than one portion.

To run it you need Windows, Python 3.10 or newer and an EV3 paired with the computer over Bluetooth. Put your EV3's MAC address in ROBOT_MAC_ADDRESS in server.py. Then, in the RobotProgram - py folder, make a venv with python -m venv .venv, install the packages with .venv\Scripts\pip install -r requirements.txt, and start the server with .venv\Scripts\python Kibo\server.py. After that open http://127.0.0.1:5000 in the browser.

What's not done yet: a feeding schedule, choosing the amount of food on the site, and water. The amount of food left in the container is also just a number in the code for now, the robot doesn't actually measure it.
