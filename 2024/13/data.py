import numpy as np

with open("data.txt", "r") as f:
    raw_machines = f.read().split("\n\n")


def make_button_array(raw_button):
    x_increment = int(raw_button[raw_button.find("X+") +
                                 2:raw_button.find(",")])
    y_increment = int(raw_button[raw_button.find("Y+") + 2:])
    return np.array([x_increment, y_increment])


def make_prize_array(raw_button):
    x_goal = int(raw_button[raw_button.find("X=") + 2:raw_button.find(",")])
    y_goal = int(raw_button[raw_button.find("Y=") + 2:])
    return np.array([x_goal, y_goal])


machines = []
for raw_machine in raw_machines:
    splits = raw_machine.split("\n")
    button_a = make_button_array(splits[0])
    button_b = make_button_array(splits[1])
    prize = make_prize_array(splits[2])
    machines.append((button_a, button_b, prize))
