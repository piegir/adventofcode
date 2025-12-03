import numpy as np

from data import map_array

map_status = map_array
previous_map_status = map_status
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
        print("Exiting top")
        return True
    if col_idx < 0:
        print("Exiting left")
        return True
    if row_idx >= map_status.shape[0]:
        print("Exiting bottom")
        return True
    if col_idx >= map_status.shape[1]:
        print("Exiting right")
        return True
    return False


def move_to_next(row_idx, col_idx, next_row_idx, next_col_idx):
    map_status[next_row_idx, next_col_idx] = map_status[row_idx, col_idx]
    map_status[row_idx, col_idx] = explored_character


current_row, current_col = 0, 0
if up_character in map_status:
    current_row, current_col = np.where(map_status == up_character)
if down_character in map_status:
    current_row, current_col = np.where(map_status == down_character)
if left_character in map_status:
    current_row, current_col = np.where(map_status == left_character)
if right_character in map_status:
    current_row, current_col = np.where(map_status == right_character)

while True:
    print(map_status)
    next_row, next_col = next_position(current_row, current_col)

    if is_outside(next_row, next_col):
        map_status[current_row, current_col] = explored_character
        print("Exiting the map")
        break

    if map_status[next_row, next_col] == wall_character:
        print("Found a wall")
        if previous_map_status[current_row, current_col] == explored_character:
            print("Avoid going in an infinite loop")
            break
        map_status[current_row,
                   current_col] = next_characters[map_status[current_row,
                                                             current_col][0]]
    else:
        previous_map_status = map_status
        move_to_next(current_row, current_col, next_row, next_col)
        current_row, current_col = next_row, next_col

result = np.count_nonzero(map_status == explored_character)
print(result)
