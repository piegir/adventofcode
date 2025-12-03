import numpy as np

with open("keypads.txt", "r") as f:
    raw_data = f.read()

splits = raw_data.split("\n\n")

raw_numeric_keypad = splits[0].split("\n")
raw_direction_keypad = splits[1].split("\n")


def process_row(row):
    filtered_row = row.replace(" | ", ",").replace(" ", "").replace("|", "")
    return filtered_row.split(",")


numeric_keypad = np.array([
    process_row(row) for row in raw_numeric_keypad
    if "+" not in row and row != ""
])
numeric_keypad_locations = {
    str(numeric_keypad[row, col]): (row, col)
    for row in range(len(numeric_keypad))
    for col in range(len(numeric_keypad[0]))
}
direction_keypad = np.array([
    process_row(row) for row in raw_direction_keypad
    if "+" not in row and row != ""
])
direction_keypad_locations = {
    str(direction_keypad[row, col]): (row, col)
    for row in range(len(direction_keypad))
    for col in range(len(numeric_keypad[0]))
}
