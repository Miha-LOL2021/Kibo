from flask import Flask, render_template
from robot_controller import RobotController

ROBOT_MAC_ADDRESS = "00:16:53:82:FA:E4"

app = Flask(__name__)

controller = RobotController(ROBOT_MAC_ADDRESS)

@app.route("/")
def say_hello():
    return render_template("index.html")

@app.route("/give-food", methods=["POST"])
def give_food():
    controller.add_command({"command": "give_food", "grams": 60})
    return "Command accepted"

if __name__ == "__main__":
    controller.start()
    app.run()
