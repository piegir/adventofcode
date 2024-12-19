from utils.parse_input import parse_file
import numpy as np

coordinates = np.array(parse_file("data.txt", ","))


def fill_array_with_falling_bytes(map_array, coords, number_of_bytes_fallen):
    for byte_count, coord in enumerate(coords):
        if byte_count == number_of_bytes_fallen:
            break
        map_array[coord[1], coord[0]] = "#"
    return map_array
