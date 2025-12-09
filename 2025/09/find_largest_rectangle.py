import numpy as np
from utils.parse_input import parse_file

coordinates = np.array(parse_file("data.txt", separator=","))

areas = {
    (i, j): np.prod(np.abs(coordinates[i] - coordinates[j]) + 1)
    for i in range(len(coordinates))
    for j in range(i + 1, len(coordinates))
}

sorted_areas = sorted(areas.items(), key=lambda x: (x[1], x[0]))

max_pair, max_area = sorted_areas[-1]
print(max_area)
