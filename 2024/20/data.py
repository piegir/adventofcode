import numpy as np

with open("data.txt", "r") as f:
    raw_data = f.read()

map_array = np.array([[char for char in line] for line in raw_data.split("\n")
                      if line != ""])


def print_map(map_status):
    for row in map_status:
        print("".join(row))


print_map(map_array)
