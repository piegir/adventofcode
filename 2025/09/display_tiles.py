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

max_pair, max_area = sorted_areas[-1]

first_tile = coordinates[max_pair[0]]
second_tile = coordinates[max_pair[1]]

plt.plot(coordinates[:, 0], coordinates[:, 1])
plt.plot([first_tile[0], second_tile[0]], [first_tile[1], second_tile[1]],
         c="r")

plt.show()
