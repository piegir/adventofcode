from collections.abc import Callable
from itertools import product


class Microwave:

    def __init__(self):
        self.value = 0

    def append(self, val):
        self.value = 10 * self.value + val

    def multiply(self, val):
        self.value *= val

    def divide(self, val):
        self.value = int(self.value / val)

    def replace(self, val1, val2):
        list_values = list(str(self.value))
        for i in range(len(list_values)):
            if int(list_values[i]) == val1:
                list_values[i] = str(val2)
        self.value = int("".join(list_values))

    def octal(self):
        self.value = int(oct(self.value)[2:])

    def backspace(self):
        self.value = int(self.value / 10)


def get_function_from_instruction(instruction: str):
    instruction_content = instruction[1:-1]
    if instruction_content.isdigit():
        append_value = int(instruction_content)

        def append(m: Microwave) -> None:
            m.append(append_value)
            return

        return append
    if instruction_content[0] == "*":
        multiply_value = int(instruction_content[1])

        def multiply(m: Microwave) -> None:
            m.multiply(multiply_value)
            return

        return multiply
    if instruction_content[0] == "/":
        divide_value = int(instruction_content[1])

        def divide(m: Microwave) -> None:
            m.divide(divide_value)
            return

        return divide
    if instruction_content[1:3] == "->":
        replace_val1 = int(instruction_content[0])
        replace_val2 = int(instruction_content[-1])

        def replace(m: Microwave) -> None:
            m.replace(replace_val1, replace_val2)
            return

        return replace
    if instruction_content == "oct":

        def octal(m: Microwave) -> None:
            m.octal()
            return

        return octal
    if instruction_content == "bksp":

        def backspace(m: Microwave) -> None:
            m.backspace()
            return

        return backspace


def skip(m: Microwave):
    return


def main():
    with open("data.txt", "r") as f:
        raw_data = f.readline().strip()

    allowed_instructions_str = raw_data.split(" ")
    allowed_instructions: list[Callable] = []
    for instruction in allowed_instructions_str:
        allowed_instructions.append(get_function_from_instruction(instruction))
    allowed_instructions.append(skip)
    print(
        f"Allowed instructions: {[allowed_instruction.__name__ for allowed_instruction in allowed_instructions]}"
    )

    numbers_obtained = set()
    all_3_button_presses = list(product(allowed_instructions, repeat=3))
    for button_combo in all_3_button_presses:
        microwave = Microwave()
        for function in button_combo:
            function(microwave)
        numbers_obtained.add(microwave.value)

    print(f"Sum of number: {sum(numbers_obtained)}")


if __name__ == "__main__":
    main()
