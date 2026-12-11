from collections import deque
from collections.abc import Callable
from copy import deepcopy


class Microwave:

    def __init__(self):
        self.value = 0

    def append(self, val):
        new_value = 10 * self.value + val
        if new_value > 9999:
            return
        self.value = new_value

    def multiply(self, val):
        new_value = self.value * val
        if new_value > 9999:
            return
        self.value = new_value

    def divide(self, val):
        self.value = int(self.value / val)

    def replace(self, val1, val2):
        list_values = list(str(self.value))
        for i in range(len(list_values)):
            if int(list_values[i]) == val1:
                list_values[i] = str(val2)
        self.value = int("".join(list_values))

    def octal(self):
        new_value = int(oct(self.value)[2:])
        if new_value > 9999:
            return
        self.value = new_value

    def backspace(self):
        self.value = int(self.value / 10)


def get_function_from_instruction(instruction: str):
    instruction_content = instruction[1:-1]
    if instruction_content.isdigit():
        append_value = int(instruction_content)

        def append(m: Microwave) -> None:
            m.append(append_value)

        return append
    if instruction_content[0] == "*":
        multiply_value = int(instruction_content[1])

        def multiply(m: Microwave) -> None:
            m.multiply(multiply_value)

        return multiply
    if instruction_content[0] == "/":
        divide_value = int(instruction_content[1])

        def divide(m: Microwave) -> None:
            m.divide(divide_value)

        return divide
    if instruction_content[1:3] == "->":
        replace_val1 = int(instruction_content[0])
        replace_val2 = int(instruction_content[-1])

        def replace(m: Microwave) -> None:
            m.replace(replace_val1, replace_val2)

        return replace
    if instruction_content == "oct":

        def octal(m: Microwave) -> None:
            m.octal()

        return octal
    if instruction_content == "bksp":

        def backspace(m: Microwave) -> None:
            m.backspace()

        return backspace


class Combo:

    def __init__(self, m: Microwave, b: list[Callable]):
        self.microwave = m
        self.buttons = b


def find_numbers_bfs(allowed_instructions: list[Callable], max_depth=None):
    combos_to_explore: deque[Combo] = deque()
    numbers_found = [0]
    combos_to_explore.append(Combo(m=Microwave(), b=[]))
    while combos_to_explore:
        starting_combo = combos_to_explore.popleft()
        for instruction in allowed_instructions:
            current_combo = deepcopy(starting_combo)
            current_microwave = current_combo.microwave
            instruction(current_microwave)
            new_number = current_microwave.value
            if new_number in numbers_found:
                continue
            numbers_found.append(new_number)
            current_combo.buttons.append(instruction)
            if max_depth is not None and len(
                    current_combo.buttons) == max_depth:
                continue
            combos_to_explore.append(current_combo)

    return numbers_found


def main():
    with open("data.txt", "r") as f:
        raw_data = f.readline().strip()

    allowed_instructions_str = raw_data.split(" ")
    allowed_instructions: list[Callable] = []
    for instruction in allowed_instructions_str:
        allowed_instructions.append(get_function_from_instruction(instruction))
    print(
        f"Allowed instructions: {[allowed_instruction.__name__ for allowed_instruction in allowed_instructions]}"
    )

    numbers_obtained_max_3 = find_numbers_bfs(allowed_instructions,
                                              max_depth=3)
    print(
        f"Sum of numbers for 3 button presses: {sum(numbers_obtained_max_3)}")

    numbers_obtained_all = find_numbers_bfs(allowed_instructions)
    print(
        f"Sum of numbers for any button presses: {sum(numbers_obtained_all)}")


if __name__ == "__main__":
    main()
