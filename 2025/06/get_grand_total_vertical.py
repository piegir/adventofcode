import numpy as np
from common import sum_or_prod_array

with open("data.txt", "r") as f:
    lines = [line for line in f.read().split("\n") if line != ""]

# Fill ending spaces
max_len = max([len(line) for line in lines])
full_lines = [list(line.ljust(max_len)) for line in lines]
char_array = np.array(full_lines)

# Build vertical number groups
groups = []
group = []
op = None
for column in char_array.transpose():
    if np.all(column == " "):
        group.append(op)
        groups.append(group)
        group = []
        continue
    number = "".join(column[:-1])
    group.append(number)
    if column[-1] != " ":
        op = column[-1]

# Last group
group.append(op)
groups.append(group)

total = 0
for group in groups:
    group_val = sum_or_prod_array(group)
    total += group_val
print(total)
