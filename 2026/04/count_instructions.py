import numpy as np
from itertools import permutations

UNKNOWN = "?"


def check_instructions_against_barcode(instructions, barcode):
    repeat = int(np.ceil(len(barcode) / len(instructions)))
    full_instructions = np.array((list(instructions) * repeat)[:len(barcode)])
    places_to_check = np.where(barcode != UNKNOWN)[0]
    crucial_instructions = full_instructions[places_to_check]
    crucial_barcode = barcode[places_to_check]
    instruction_valid = all(crucial_instructions == crucial_barcode)
    return instruction_valid


def all_possible_instructions(barcode):
    readable_indices = np.where(barcode != UNKNOWN)[0]
    readable_part = barcode[readable_indices]
    unique_chars = np.unique(readable_part)
    max_part = barcode[readable_indices[0]:readable_indices[-1] + 1]
    max_part_filled = max_part.copy()
    max_part_filled[max_part == UNKNOWN] = "r"

    min_length = len(unique_chars)
    max_length = len(max_part)
    all_instructions = []
    for instructions_length in range(min_length, max_length + 1):
        all_instructions_of_that_length = list(
            permutations(max_part_filled, instructions_length))
        allowed_instructions = [
            inst for inst in all_instructions_of_that_length
            if all([char in inst for char in unique_chars])
        ]
        all_instructions += allowed_instructions

    return all_instructions


def find_instructions_for_barcode(barcode):
    if all(barcode == UNKNOWN):
        instruction = ["r"]
        return 1, instruction

    readable_part = barcode[np.where(barcode != UNKNOWN)[0]]
    if len(np.unique(readable_part)) == 1:
        instruction = [str(readable_part[0])]
        return 1, instruction

    all_instructions = all_possible_instructions(barcode)
    for instruction in all_instructions:
        if check_instructions_against_barcode(instruction, barcode):
            return len(instruction), np.array(instruction, dtype=str)

    return 0, []


def count_all_instructions(barcode_lines):
    instructions_count = 0
    for barcode_line in barcode_lines:
        count, _ = find_instructions_for_barcode(barcode_line)
        if count == 0:
            continue
        instructions_count += count
    return instructions_count


if __name__ == "__main__":
    with open("data.txt", "r") as f:
        raw_data = f.readlines()
    barcode_lines = [np.array(list(line.strip())) for line in raw_data]
    instructions_count = count_all_instructions(barcode_lines)
    print(f"Total count: {instructions_count}")
