import numpy as np
from itertools import product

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


def find_fewest_presses(indicators, buttons):
    configurations = product(range(2), repeat=len(buttons))
    working_configs = []
    for config in configurations:
        config_array = np.array(config).reshape((len(config), 1))
        result_from_config = np.sum(config_array * buttons, axis=0) % 2
        if np.all(result_from_config == indicators):
            working_configs.append(config)
    sorted_configs = sorted(working_configs, key=lambda x: sum(x))
    best_config = sorted_configs[0]
    print(indicators, best_config)
    return sum(best_config)


def main():
    with open("data.txt", "r") as f:
        lines = [line for line in f.read().split("\n") if line != ""]

    total_presses = 0
    for line in lines:
        indicators, buttons, _ = parse_line(line)
        total_presses += find_fewest_presses(indicators, buttons)
    print(total_presses)


if __name__ == "__main__":
    main()
