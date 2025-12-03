import numpy as np

with open("data.txt", "r") as f:
    raw_data = f.read()

splits = raw_data.split("\n\n")

map_array = np.array([[char for char in line] for line in splits[0].split("\n")
                      if line != ""])

movement_array = np.array([char for char in splits[1] if char != "\n"])


def print_map(map_status):
    for index, row in enumerate(map_status):
        print(index, "".join(row))
