import numpy as np
with open("data.txt", "r") as f:
    raw_data = f.readlines()

str_array = np.array([list(line.strip()) for line in raw_data])
binary_array: np.ndarray = str_array == "#"

dims = binary_array.shape
square_count = 0
for i in range(dims[0] - 1):
    for j in range(dims[1] - 1):
        if not binary_array[i, j]:
            # Starting corner
            continue
        # Define top-right corner with horizontal and vertical offsets (vector), limit them based on right, bottom and left edges hits
        for horizontal_offset in range(1, min(dims[0] - i, dims[1] - j)):
            for vertical_offset in range(
                    0, min(dims[0] - i - horizontal_offset, j + 1)):
                if not binary_array[i + vertical_offset,
                                    j + horizontal_offset]:
                    # Top-right corner
                    continue
                if not binary_array[i + horizontal_offset,
                                    j - vertical_offset]:
                    # Bottom-left corner
                    continue
                if not binary_array[i + vertical_offset + horizontal_offset,
                                    j + horizontal_offset - vertical_offset]:
                    # Opposite corner (sum of other corners vectors)
                    continue
                square_count += 1

print(square_count)
