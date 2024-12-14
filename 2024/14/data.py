import numpy as np

with open("data.txt", "r") as f:
    raw_robots = f.readlines()


def make_array(raw_position):
    x_pos = int(raw_position[raw_position.find("=") +
                             1:raw_position.find(",")])
    y_pos = int(raw_position[raw_position.find(",") + 1:])
    return np.array([x_pos, y_pos])


robot_positions = []
robot_velocities = []
for raw_robot in raw_robots:
    splits = raw_robot.split(" ")
    position = make_array(splits[0])
    velocity = make_array(splits[1])
    robot_positions.append(position)
    robot_velocities.append(velocity)

robot_positions = np.array(robot_positions)
robot_velocities = np.array(robot_velocities)
