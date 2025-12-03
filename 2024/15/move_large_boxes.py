import numpy as np

from data import map_array, movement_array, print_map

left_character = "<"
right_character = ">"
up_character = "^"
down_character = "v"

robot_character = "@"
box_character = "O"
left_box_character = "["
right_box_character = "]"
wall_character = "#"
empty_character = "."

next_characters = {
    up_character: right_character,
    right_character: down_character,
    down_character: left_character,
    left_character: up_character
}


def make_larger_map_array(map_status):
    larger_map_array = np.repeat(map_status, 2, axis=1)
    for row_idx in range(larger_map_array.shape[0]):
        for col_idx in range(larger_map_array.shape[1]):
            if larger_map_array[row_idx, col_idx] == box_character:
                larger_map_array[row_idx, col_idx:col_idx + 2] = [
                    left_box_character, right_box_character
                ]
            if larger_map_array[row_idx, col_idx] == robot_character:
                larger_map_array[row_idx, col_idx + 1] = empty_character
    return larger_map_array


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


def find_box_impacted_positions(row_idx, col_idx, motion_character):
    next_positions = []
    if motion_character == up_character:
        next_positions = [(row_idx - 1, col_idx), (row_idx - 1, col_idx + 1)]
    if motion_character == down_character:
        next_positions = [(row_idx + 1, col_idx), (row_idx + 1, col_idx + 1)]
    if motion_character == left_character:
        next_positions = [(row_idx, col_idx - 1)]
    if motion_character == right_character:
        next_positions = [(row_idx, col_idx + 2)]
    return next_positions


def try_move_box_to_next(row_idx, col_idx, motion_character, map_status):
    impacted_positions = find_box_impacted_positions(row_idx, col_idx,
                                                     motion_character)

    for impacted_position in impacted_positions:
        if map_status[impacted_position[0],
                      impacted_position[1]] == wall_character:
            return False
        if map_status[impacted_position[0],
                      impacted_position[1]] == left_box_character:
            if not try_move_box_to_next(impacted_position[0],
                                        impacted_position[1], motion_character,
                                        map_status):
                return False
        if map_status[impacted_position[0],
                      impacted_position[1]] == right_box_character:
            if not try_move_box_to_next(impacted_position[0],
                                        impacted_position[1] - 1,
                                        motion_character, map_status):
                return False
    return True


def move_box_to_next(row_idx, col_idx, motion_character, map_status):
    # Assumes `try_move_box_to_next` has been run before, therefore no possibility checks are done in here
    impacted_positions = find_box_impacted_positions(row_idx, col_idx,
                                                     motion_character)

    for impacted_position in impacted_positions:
        if map_status[impacted_position[0],
                      impacted_position[1]] == left_box_character:
            move_box_to_next(impacted_position[0], impacted_position[1],
                             motion_character, map_status)
        if map_status[impacted_position[0],
                      impacted_position[1]] == right_box_character:
            move_box_to_next(impacted_position[0], impacted_position[1] - 1,
                             motion_character, map_status)

    next_box_row, next_box_col = find_next_position(row_idx, col_idx,
                                                    motion_character)

    # Empty previous box area
    map_status[row_idx, col_idx] = empty_character
    map_status[row_idx, col_idx + 1] = empty_character

    # Fill new box area (if we move left/right, we overwrite one previously set empty character)
    map_status[next_box_row, next_box_col] = left_box_character
    map_status[next_box_row, next_box_col + 1] = right_box_character


def move_robot_to_next(row_idx, col_idx, motion_character, map_status):
    next_row_idx, next_col_idx = find_next_position(row_idx, col_idx,
                                                    motion_character)
    if map_status[next_row_idx, next_col_idx] == wall_character:
        # Found a wall, couldn't move
        return False
    elif map_status[next_row_idx, next_col_idx] == left_box_character:
        # Found left part of a box
        if not try_move_box_to_next(next_row_idx, next_col_idx,
                                    motion_character, map_status):
            # Couldn't move it
            return False
        # Moving it
        move_box_to_next(next_row_idx, next_col_idx, motion_character,
                         map_status)
    elif map_status[next_row_idx, next_col_idx] == right_box_character:
        # Found right part of a box
        if not try_move_box_to_next(next_row_idx, next_col_idx - 1,
                                    motion_character, map_status):
            # Couldn't move it
            return False
        # Moving it
        move_box_to_next(next_row_idx, next_col_idx - 1, motion_character,
                         map_status)
    else:
        # Found no obstacle, moving freely
        pass

    map_status[next_row_idx, next_col_idx] = robot_character
    map_status[row_idx, col_idx] = empty_character
    return True


def find_robot(map_status):
    robot_row, robot_col = np.where(map_status == robot_character)
    return robot_row[0], robot_col[0]


def find_boxes(map_status):
    boxes_positions = np.array(
        np.where(map_status == left_box_character)).transpose()
    return boxes_positions


def compute_gps_position(row_idx, col_idx):
    return 100 * col_idx + row_idx


modified_map = make_larger_map_array(map_array)
for motion_count, motion in enumerate(movement_array):
    row, col = find_robot(modified_map)
    previous_map = modified_map.copy()
    robot_moved = move_robot_to_next(row, col, motion, modified_map)

print_map(modified_map)
final_boxes = find_boxes(modified_map)
print(np.sum([compute_gps_position(row, col) for col, row in final_boxes]))
