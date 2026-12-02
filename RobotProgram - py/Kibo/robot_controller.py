import threading
from queue import Queue
from robot import Robot

class RobotController:
    def __init__(self, mac_address):
        self.mac_address = mac_address
        self.commands = Queue()

    def add_command(self, command):
        self.commands.put(command)

    def run(self):
        robot = Robot(self.mac_address)

        while True:
            command = self.commands.get()

            if command["command"] == "give_food":
                if "grams" in command:
                    try:
                        robot.give_food(command["grams"])
                    except Exception as e:
                        print(e)
                else:
                    raise ValueError("command 'give_food' requires 'grams'")
            else:
                raise ValueError(f"unknown command: {command!r}")

    def start(self):
        t = threading.Thread(target=self.run, daemon=True)
        t.start()