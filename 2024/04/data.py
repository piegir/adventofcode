import numpy as np

with open("data.txt", "r") as f:
    raw_data = f.read()
letter_array = np.array([[letter for letter in line]
                         for line in raw_data.split("\n")])
print(letter_array)
