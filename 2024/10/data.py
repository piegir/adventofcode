import numpy as np

with open("data.txt", "r") as f:
    lines = f.readlines()
raw_data = np.array([list(map(int, list(line.strip()))) for line in lines])
print(raw_data)
