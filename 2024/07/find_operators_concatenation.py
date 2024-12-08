from data import lines

from itertools import product


def display_line_operation(val, nums, ops, real_val):
    line_string = f"{val} ?="
    for i in range(len(ops)):
        line_string += f" {nums[i]} {ops[i]}"
    line_string += f" {nums[-1]}"
    line_string += f" = {real_val}"
    print(line_string)


result = 0
for line_value, line_numbers in lines:
    number_of_operations = len(line_numbers) - 1
    operator_combinations = list(
        product(["+", "*", "||"], repeat=number_of_operations))
    for operator_combination in operator_combinations:
        final_value = line_numbers[0]
        for operator_index, operator in enumerate(operator_combination):
            if operator == "*":
                final_value *= line_numbers[operator_index + 1]
            if operator == "+":
                final_value += line_numbers[operator_index + 1]
            if operator == "||":
                final_value = int(
                    f"{final_value}{line_numbers[operator_index + 1]}")

        # display_line_operation(line_value, line_numbers, operator_combination, final_value)
        if final_value == line_value:
            result += final_value
            break

print(result)
