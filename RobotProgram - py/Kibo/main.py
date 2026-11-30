from ctypes import c_wchar

from Robot import Robot

robot = Robot("00:16:53:82:FA:E4")

while True:
    print("\n" * 100)
    userInput = input("1. Give food\n2. Exit\nSelect option: ")

    match userInput:
        case "1":
            print("\n" * 100)
            gramsOfFood = input("Enter amount of food in grams: ")

            if (gramsOfFood.isdigit()):
                robot.GiveFood(int(gramsOfFood))
            else:
                print("Amount of food must be number. Press 'Enter' to return to the menu")
                input()

        case "2":
            break

        case _:
            print(f"There is no such a option '{userInput}'")