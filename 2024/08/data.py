import numpy as np

with open("data.txt", "r") as f:
    raw_data = f.read()

map_array = np.array([[char for char in line] for line in raw_data.split("\n")
                      if line != ""])

print(map_array)
