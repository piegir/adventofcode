import numpy as np

from data import map_array, movement_array, print_map

left_character = "<"
right_character = ">"
up_character = "^"
down_character = "v"

robot_character = "@"
box_character = "O"
wall_character = "#"
empty_character = "."

next_characters = {
    up_character: right_character,
    right_character: down_character,
    down_character: left_character,
    left_character: up_character
}


def find_next_position(row_idx, col_idx, motion_character):
    if motion_character == up_character:
        return row_idx - 1, col_idx
    if motion_character == down_character:
        return row_idx + 1, col_idx
    if motion_character == left_character:
        return row_idx, col_idx - 1
    if motion_character == right_character:
        return row_idx, col_idx + 1
    return -1, -1


def move_to_next(row_idx, col_idx, motion_character, map_status):
    next_row_idx, next_col_idx = find_next_position(row_idx, col_idx,
                                                    motion_character)
    if map_status[next_row_idx, next_col_idx] == wall_character:
        return False
    if map_status[next_row_idx, next_col_idx] == box_character:
        if not move_to_next(next_row_idx, next_col_idx, motion_character,
                            map_status):
            return False

    map_status[next_row_idx, next_col_idx] = map_status[row_idx, col_idx]
    map_status[row_idx, col_idx] = empty_character
    return True


def find_robot(map_status):
    robot_row, robot_col = np.where(map_status == robot_character)
    return robot_row, robot_col


def find_boxes(map_status):
    boxes_positions = np.array(
        np.where(map_status == box_character)).transpose()
    return boxes_positions


def compute_gps_position(row_idx, col_idx):
    return 100 * col_idx + row_idx


modified_map = map_array.copy()
for motion in movement_array:
    row, col = find_robot(modified_map)
    move_to_next(row, col, motion, modified_map)

print_map(modified_map)
final_boxes = find_boxes(modified_map)
print(np.sum([compute_gps_position(row, col) for col, row in final_boxes]))
