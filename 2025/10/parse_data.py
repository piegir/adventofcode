import numpy as np

ON_CHAR = "#"


def parse_line(line: str):
    parts = line.split(" ")
    indicators_str = parts[0]
    indicators = np.array(
        [indicator == ON_CHAR for indicator in indicators_str[1:-1]],
        dtype=int)
    buttons_list = parts[1:-1]
    buttons_int = [[
        int(button_str) for button_str in buttons_str[1:-1].split(",")
    ] for buttons_str in buttons_list]
    buttons = []
    for button_int in buttons_int:
        button = 0 * indicators
        button[button_int] = 1
        buttons.append(button)
    buttons = np.array(buttons)
    joltages_str = parts[-1]
    joltages = np.array(
        [int(joltage_str) for joltage_str in joltages_str[1:-1].split(",")])
    return indicators, buttons, joltages
