import numpy as np

from data import letter_array

pattern = np.array([
    ["M", ".", "S"],
    [".", "A", "."],
    ["M", ".", "S"],
])

expected_comparison = (pattern != ".")

total_count = 0
for row_index in range(len(letter_array) - len(pattern) + 1):
    for column_index in range(len(letter_array[0]) - len(pattern[0]) + 1):
        current_area = letter_array[row_index:row_index + len(pattern),
                                    column_index:column_index +
                                    len(pattern[0])]
        rotated_pattern = pattern
        for i in range(4):
            rotated_pattern = np.rot90(rotated_pattern)
            compare = (current_area == rotated_pattern)
            is_match = np.array_equal(compare, expected_comparison)
            if is_match:
                total_count += 1

print(total_count)
