from data import robot_positions, robot_velocities
import numpy as np
import cv2

room_width = 101
room_height = 103
horizontal_start = 28
horizontal_period = 103
vertical_start = 77
vertical_period = 101


def display_positions(positions):
    room_map = np.zeros((room_height, room_width))
    for index, robot in enumerate(positions):
        room_map[robot[1], robot[0]] = 1
    cv2.imshow("view", cv2.resize(room_map,
                                  (room_width * 10, room_height * 10)))
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def compute_positions_at_time(t, positions, velocities):
    new_positions = np.mod(positions + t * velocities,
                           [room_width, room_height])
    return new_positions


current_time = 0
while True:
    if (current_time % horizontal_period
            == horizontal_start) and (current_time % vertical_period
                                      == vertical_start):
        print(current_time)
        new_robot_positions = compute_positions_at_time(
            current_time, robot_positions, robot_velocities)
        display_positions(new_robot_positions)
        break
    current_time += 1
