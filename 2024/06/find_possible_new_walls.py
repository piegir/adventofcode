import numpy as np

from data import map_array

left_character = "<"
right_character = ">"
up_character = "^"
down_character = "v"
explored_character = "X"
wall_character = "#"

next_characters = {
    up_character: right_character,
    right_character: down_character,
    down_character: left_character,
    left_character: up_character
}


def find_starting_character(arr):
    starting_row, starting_col = 0, 0
    if up_character in arr:
        starting_row, starting_col = np.where(arr == up_character)
    if down_character in arr:
        starting_row, starting_col = np.where(arr == down_character)
    if left_character in arr:
        starting_row, starting_col = np.where(arr == left_character)
    if right_character in arr:
        starting_row, starting_col = np.where(arr == right_character)
    return starting_row, starting_col


def test_modified_path(new_wall_row_idx, new_wall_col_idx):
    map_status = map_array.copy()
    map_status[new_wall_row_idx, new_wall_col_idx] = wall_character
    explored_map = {
        character: map_status.copy()
        for character in
        [up_character, down_character, left_character, right_character]
    }

    def next_position(row_idx, col_idx):
        current_character = map_status[row_idx, col_idx]
        if current_character == up_character:
            return row_idx - 1, col_idx
        if current_character == down_character:
            return row_idx + 1, col_idx
        if current_character == left_character:
            return row_idx, col_idx - 1
        if current_character == right_character:
            return row_idx, col_idx + 1
        return -1, -1

    def is_outside(row_idx, col_idx):
        if row_idx < 0:
            return True
        if col_idx < 0:
            return True
        if row_idx >= map_status.shape[0]:
            return True
        if col_idx >= map_status.shape[1]:
            return True
        return False

    def move_to_next(row_idx, col_idx, next_row_idx, next_col_idx):
        map_status[next_row_idx, next_col_idx] = map_status[row_idx, col_idx]
        map_status[row_idx, col_idx] = explored_character

    current_row, current_col = find_starting_character(map_status)

    while True:
        next_row, next_col = next_position(current_row, current_col)

        if is_outside(next_row, next_col):
            return True

        if map_status[next_row, next_col] == wall_character:
            this_direction = map_status[current_row, current_col][0]
            if explored_map[this_direction][current_row,
                                            current_col] == explored_character:
                return False
            explored_map[this_direction][current_row,
                                         current_col] = explored_character
            map_status[current_row, current_col] = next_characters[map_status[
                current_row, current_col][0]]
        else:
            move_to_next(current_row, current_col, next_row, next_col)
            current_row, current_col = next_row, next_col


possible_new_wall_positions = np.array(np.where(map_array != "#")).transpose()

starting_position = find_starting_character(map_array)

possible_new_wall_positions = [
    position for position in possible_new_wall_positions
    if (position[0] != starting_position[0][0]) or (
        position[1] != starting_position[1][0])
]

total_count = 0
successful_count = 0
infinite_loop_count = 0
for new_wall_position in possible_new_wall_positions:
    total_count += 1
    successfully_exited = test_modified_path(new_wall_position[0],
                                             new_wall_position[1])
    successful_count += successfully_exited
    infinite_loop_count += (1 - successfully_exited)
    print(f"{infinite_loop_count} loop placements, {total_count} processed,"
          f"{len(possible_new_wall_positions) - total_count} left to process.")

print(infinite_loop_count)
