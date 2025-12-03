import numpy as np

with open("data.txt", "r") as f:
    BATTERIES = [line.strip() for line in f.readlines()]


def get_highest_digit(section, allowed_len, output):
    if len(output) == EXPECTED_LENGTH:
        return output
    max_start = len(section) - allowed_len + 1
    highest_digit_index = np.argmax(
        [int(digit_str) for digit_str in section[:max_start]])
    output += section[highest_digit_index]
    section = section[highest_digit_index + 1:]
    allowed_len -= 1
    return get_highest_digit(section, allowed_len, output)


def get_total_joltage():
    total_joltage = 0
    for battery in BATTERIES:
        joltage = int(get_highest_digit(battery, EXPECTED_LENGTH, ""))
        total_joltage += joltage
    return total_joltage


if __name__ == "__main__":
    EXPECTED_LENGTH = 2
    total_joltage_2 = get_total_joltage()
    print(
        f"For batteries with length {EXPECTED_LENGTH}, total joltage is {total_joltage_2}"
    )

    EXPECTED_LENGTH = 12
    total_joltage_12 = get_total_joltage()
    print(
        f"For batteries with length {EXPECTED_LENGTH}, total joltage is {total_joltage_12}"
    )
