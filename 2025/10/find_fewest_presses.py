import numpy as np
from itertools import product
from parse_data import parse_line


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
