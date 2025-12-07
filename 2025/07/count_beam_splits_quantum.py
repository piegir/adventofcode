import numpy as np
from common import display_manifold

START_CHAR = "S"
EMPTY_CHAR = "."
SPLITTER_CHAR = "^"
BEAM_CHAR = "|"

with open("data.txt", "r") as f:
    lines = [line for line in f.read().split("\n") if line != ""]

pure_manifold_array = np.array([list(line) for line in lines])
print("Starting manifold:")
display_manifold(pure_manifold_array)

start_row, start_col = np.where(pure_manifold_array == START_CHAR)
start_row, start_col = start_row[0], start_col[0]

manifold_array = pure_manifold_array.copy()
stored_timelines = np.zeros(manifold_array.shape, dtype=int)


def get_number_of_timelines(row, col):
    if row >= manifold_array.shape[0] or col >= manifold_array.shape[1]:
        return 1
    if stored_timelines[row, col] != 0:
        return stored_timelines[row, col]
    if manifold_array[row, col] == EMPTY_CHAR:
        manifold_array[row, col] = BEAM_CHAR
        num_timelines_below = get_number_of_timelines(row + 1, col)
        stored_timelines[row, col] = num_timelines_below
        return num_timelines_below
    if manifold_array[row, col] == SPLITTER_CHAR:
        num_timelines_left = get_number_of_timelines(row, col - 1)
        stored_timelines[row, col - 1] = num_timelines_left
        num_timelines_right = get_number_of_timelines(row, col + 1)
        stored_timelines[row, col + 1] = num_timelines_right
        num_timelines_total = num_timelines_left + num_timelines_right
        stored_timelines[row, col] = num_timelines_total
        return num_timelines_total


number_of_timelines = get_number_of_timelines(start_row + 1, start_col)

print("Ending manifold:")
display_manifold(manifold_array)
print(number_of_timelines)
