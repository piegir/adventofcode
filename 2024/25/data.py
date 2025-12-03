import numpy as np

with open("data.txt", "r") as f:
    raw_data = f.read()

filled_row = "#####"
empty_row = "....."

splits = raw_data.split("\n\n")
split_splits = [[row for row in split.split("\n") if row != ""]
                for split in splits]

locks = [
    split for split in split_splits
    if split[0] == filled_row and split[-1] == empty_row
]
locks = [[list(row) for row in lock] for lock in locks]
keys = [
    split for split in split_splits
    if split[0] == empty_row and split[-1] == filled_row
]
keys = [[list(row) for row in key] for key in keys]

locks_as_numbers = np.sum(np.array(locks) == "#", axis=1)
keys_as_numbers = np.sum(np.array(keys) == "#", axis=1)
