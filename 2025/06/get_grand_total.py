import numpy as np
from common import sum_or_prod_array

with open("data.txt", "r") as f:
    lines = [line for line in f.read().split("\n") if line != ""]

string_array = np.array([[s for s in line.split(" ") if s != ""]
                         for line in lines])

result = np.apply_along_axis(sum_or_prod_array, 0, string_array)
print(sum(result))
