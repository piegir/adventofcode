import numpy as np
with open("data.txt", "r") as f:
    rolls_diagram = np.array([[c for c in line.strip()]
                              for line in f.readlines()])
    binary_rolls_diagram = np.array(rolls_diagram == "@", dtype=int)

print(rolls_diagram)
print(binary_rolls_diagram)

roll_locations = np.vstack(np.where(binary_rolls_diagram)).transpose()

accessible_rolls = 0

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
        accessible_rolls += 1

print(accessible_rolls)
