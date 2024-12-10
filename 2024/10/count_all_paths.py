import numpy as np
from data import raw_data


def explore_array(src_array, row, col, previous_value):
    if row < 0 or row >= src_array.shape[
            0] or col < 0 or col >= src_array.shape[1]:
        return 0
    current_value = src_array[row, col]
    if current_value - previous_value != 1:
        return 0
    if current_value == 9:
        return 1

    right_path_value = explore_array(src_array, row, col + 1, current_value)
    left_path_value = explore_array(src_array, row, col - 1, current_value)
    bottom_path_value = explore_array(src_array, row + 1, col, current_value)
    top_path_value = explore_array(src_array, row - 1, col, current_value)

    return right_path_value + left_path_value + bottom_path_value + top_path_value


starting_positions = np.array(np.where(raw_data == 0)).transpose()
trail_scores = []
for position in starting_positions:
    trail_score = explore_array(raw_data, position[0], position[1], -1)
    trail_scores.append(trail_score)

print(trail_scores)
print(sum(trail_scores))
