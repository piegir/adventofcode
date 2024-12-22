from data import secret_numbers
import pickle


def mix_value(secret_number, value):
    return secret_number ^ value


def prune_number(secret_number):
    return secret_number % 16777216


def step_1(number):
    temp_value = number * 64
    new_number = mix_value(number, temp_value)
    return prune_number(new_number)


def step_2(number):
    temp_value = number // 32
    new_number = mix_value(number, temp_value)
    return prune_number(new_number)


def step_3(number):
    temp_value = number * 2048
    new_number = mix_value(number, temp_value)
    return prune_number(new_number)


def evolve_number(number):
    number_1 = step_1(number)
    number_2 = step_2(number_1)
    number_3 = step_3(number_2)
    return number_3


total_sum = 0
number_of_price_changes = 2000
all_secret_numbers = []
for starting_number in secret_numbers:
    evolving_numbers = [starting_number]
    current_number = starting_number
    for _ in range(number_of_price_changes):
        current_number = evolve_number(current_number)
        evolving_numbers.append(current_number)
    all_secret_numbers.append(evolving_numbers)
    total_sum += current_number

with open(f"all_{number_of_price_changes}_secret_numbers.txt", "wb") as fp:
    pickle.dump(all_secret_numbers, fp)
print(total_sum)
