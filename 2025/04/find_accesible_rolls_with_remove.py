import numpy as np
from collections import deque
with open("data.txt", "r") as f:
    rolls_diagram = np.array([[c for c in line.strip()]
                              for line in f.readlines()])
    binary_rolls_diagram = np.array(rolls_diagram == "@", dtype=int)


def find_removable_rolls(map_array):
    roll_locations = np.vstack(np.where(map_array)).transpose()
    removable_rolls = []
    for roll_location in roll_locations:
        row, col = roll_location
        row_start = max(0, row - 1)
        row_end = min(binary_rolls_diagram.shape[0], row + 1)
        col_start = max(0, col - 1)
        col_end = min(binary_rolls_diagram.shape[1], col + 1)
        surrounding_area = binary_rolls_diagram[row_start:row_end + 1,
                                                col_start:col_end + 1]
        count_surrounding_rolls = np.sum(surrounding_area) - 1
        if count_surrounding_rolls < 4:
            removable_rolls.append([row, col])

    return removable_rolls


def remove_all_rolls(map_array):
    removable_rolls = find_removable_rolls(map_array)

    while removable_rolls:
        for roll_location in removable_rolls:
            row, col = roll_location
            map_array[row, col] = 0
        removable_rolls = find_removable_rolls(map_array)


starting_rolls_count = np.sum(binary_rolls_diagram)

remove_all_rolls(binary_rolls_diagram)

ending_rolls_count = np.sum(binary_rolls_diagram)

print(starting_rolls_count - ending_rolls_count)
