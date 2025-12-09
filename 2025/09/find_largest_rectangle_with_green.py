import numpy as np
from utils.parse_input import parse_file
import matplotlib.pyplot as plt

coordinates = np.array(parse_file("data.txt", separator=","))

areas = {
    (i, j): np.prod(np.abs(coordinates[i] - coordinates[j]) + 1)
    for i in range(len(coordinates))
    for j in range(i + 1, len(coordinates))
}

sorted_areas = sorted(areas.items(), key=lambda x: (x[1], x[0]))

# From the shape, there are big coordinate jumps that create a hole, find them
consecutive_distances = {
    i: np.sum(np.abs(coordinates[i] - coordinates[i + 1]))
    for i in range(-1,
                   len(coordinates) - 1)
}
sorted_consecutive_distances = sorted(consecutive_distances.items(),
                                      key=lambda x: (x[1], x[0]))

# The hole is defined by the two biggest jumps
forbidden_y_first = coordinates[sorted_consecutive_distances[-1][0]][1]
forbidden_y_second = coordinates[sorted_consecutive_distances[-2][0]][1]
forbidden_y_min = min(forbidden_y_first, forbidden_y_second) + 1
forbidden_y_max = max(forbidden_y_first, forbidden_y_second) - 1

for pair, area in sorted_areas[::-1]:
    first_tile = coordinates[pair[0]]
    second_tile = coordinates[pair[1]]
    area_height = abs(first_tile[1] - second_tile[1])
    start_x = min(first_tile[0], second_tile[0])
    end_x = max(first_tile[0], second_tile[0])
    start_y = min(first_tile[1], second_tile[1])
    end_y = max(first_tile[1], second_tile[1])

    # Do not allow the area to contain a tile from the big gap in the middle
    if start_y < forbidden_y_min < end_y or start_y < forbidden_y_max < end_y:
        continue

    # Do not allow the area to contain other tiles
    area_contains_other_tile = False
    for coordinate in coordinates:
        if start_x < coordinate[0] < end_x and start_y < coordinate[1] < end_y:
            area_contains_other_tile = True
            break

    # Break at the first (largest) area that doesn't contain such a tile
    if not area_contains_other_tile:
        break

print(area)

plt.plot(coordinates[:, 0], coordinates[:, 1])
plt.plot([first_tile[0], second_tile[0]], [first_tile[1], second_tile[1]],
         c="r")

plt.show()
