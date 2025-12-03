import numpy as np

with open("data.txt", "r") as f:
    raw_data = f.read()

lines = []
for raw_line in raw_data.split("\n"):
    if raw_line == "":
        continue
    splits = raw_line.split(": ")
    line_value = int(splits[0])
    line_numbers = list(map(int, splits[1].split(" ")))
    lines.append((line_value, line_numbers))
