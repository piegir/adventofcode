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
            continue
        for width in range(1, min(dims[0] - i, dims[1] - j)):
            if not binary_array[i + width, j]:
                continue
            if not binary_array[i, j + width]:
                continue
            if not binary_array[i + width, j + width]:
                continue
            square_count += 1

print(square_count)
