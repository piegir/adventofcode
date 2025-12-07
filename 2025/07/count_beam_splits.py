import numpy as np
from collections import deque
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

next_beam_locations = deque()
# row, col
next_beam_locations.append([start_row + 1, start_col])

number_of_splits = 0

while next_beam_locations:
    [row, col] = next_beam_locations.popleft()
    if row >= manifold_array.shape[0] or col >= manifold_array.shape[1]:
        continue
    if manifold_array[row, col] == BEAM_CHAR:
        continue
    if manifold_array[row, col] == EMPTY_CHAR:
        manifold_array[row, col] = BEAM_CHAR
        next_beam_locations.append([row + 1, col])
        continue
    if manifold_array[row, col] == SPLITTER_CHAR:
        number_of_splits += 1
        next_beam_locations.append([row, col - 1])
        next_beam_locations.append([row, col + 1])
        continue

print("Ending manifold:")
display_manifold(manifold_array)
print(number_of_splits)
