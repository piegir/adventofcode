from data import map_array
import numpy as np
from itertools import combinations


def is_location_inside(location):
    if location[0] < 0:
        return False
    if location[1] < 0:
        return False
    if location[0] >= len(map_array):
        return False
    if location[1] >= len(map_array[0]):
        return False
    return True


antennas = [str(char) for char in np.unique(map_array) if char != "."]

antinode_maps = {
    antenna: np.zeros(map_array.shape, dtype=bool)
    for antenna in antennas
}
for antenna in antennas:
    antenna_locations = np.array(np.where(map_array == antenna)).transpose()
    antenna_location_pairs = list(combinations(antenna_locations, 2))
    for (first_location, second_location) in antenna_location_pairs:
        first_to_second = second_location - first_location
        first_antinode = first_location - first_to_second
        second_antinode = second_location + first_to_second
        if is_location_inside(first_antinode):
            antinode_maps[antenna][first_antinode[0], first_antinode[1]] = True
        if is_location_inside(second_antinode):
            antinode_maps[antenna][second_antinode[0],
                                   second_antinode[1]] = True

all_antinodes = np.sum(
    [antinode_map for antinode_map in antinode_maps.values()], axis=0)
result = np.count_nonzero(all_antinodes)
print(result)
