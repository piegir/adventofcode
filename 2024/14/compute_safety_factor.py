from data import robot_positions, robot_velocities
import numpy as np

room_width = 101
room_height = 103
new_time = 100


def print_positions(positions):
    room_map = np.array([["."] * room_width] * room_height)
    for index, robot in enumerate(positions):
        if room_map[robot[1], robot[0]] == ".":
            room_map[robot[1], robot[0]] = "1"
        else:
            room_map[robot[1],
                     robot[0]] = str(int(room_map[robot[1], robot[0]]) + 1)
    for row in room_map:
        print("".join(row))


def compute_positions_at_time(t, positions, velocities):
    new_positions = np.mod(positions + t * velocities,
                           [room_width, room_height])
    return new_positions


def get_quadrant_positions(positions, quadrant_index):
    if quadrant_index == 0:
        return positions[(positions[:, 0] < room_width // 2) *
                         (positions[:, 1] < room_height // 2)]
    elif quadrant_index == 1:
        return positions[(positions[:, 0] > room_width // 2) *
                         (positions[:, 1] < room_height // 2)]
    elif quadrant_index == 2:
        return positions[(positions[:, 0] < room_width // 2) *
                         (positions[:, 1] > room_height // 2)]
    elif quadrant_index == 3:
        return positions[(positions[:, 0] > room_width // 2) *
                         (positions[:, 1] > room_height // 2)]


def compute_quadrant_counts(positions):
    quadrant_counts = []
    for quadrant_index in range(4):
        quadrant_positions = get_quadrant_positions(positions, quadrant_index)
        quadrant_counts.append(len(quadrant_positions))
    return quadrant_counts


new_robot_positions = compute_positions_at_time(new_time, robot_positions,
                                                robot_velocities)
print(new_robot_positions)
counts = compute_quadrant_counts(new_robot_positions)
print(np.prod(counts))
