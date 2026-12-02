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
            try:
                match command:
                    case {"command": "give_food", "grams": grams}:
                        robot.give_food(grams)
                    case {"command": "give_food"}:
                        raise ValueError("command 'give_food' requires 'grams'")
                    case _:
                        raise ValueError("unknown command")
            except Exception as e:
                print(f"Command {command!r} failed:{e}")

    def start(self):
        t = threading.Thread(target=self.run, daemon=True)
        t.start()
