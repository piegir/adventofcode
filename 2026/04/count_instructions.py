UNKNOWN = "?"


def find_shortest_working_length(barcode):
    total_length = len(barcode)
    for instruction_length in range(1, total_length + 1):
        this_length_possible = True
        for starting_index in range(instruction_length):
            current_char = None
            for i in range(starting_index, total_length, instruction_length):
                if barcode[i] == "?":
                    continue
                if current_char is None:
                    current_char = barcode[i]
                    continue
                if barcode[i] != current_char:
                    this_length_possible = False
                    break
        if this_length_possible:
            return instruction_length


def count_all_instructions(barcode_lines):
    instructions_count = 0
    for barcode_line in barcode_lines:
        count = find_shortest_working_length(barcode_line)
        if count == 0:
            continue
        instructions_count += count
    return instructions_count


if __name__ == "__main__":
    with open("data.txt", "r") as f:
        raw_data = f.readlines()
    # Part 1
    barcode_lines = [line.strip() for line in raw_data]
    instructions_count = count_all_instructions(barcode_lines)
    print(f"Total count: {instructions_count}")
    # Part 2
    single_barcode = "".join(barcode_lines)
    single_count = find_shortest_working_length(single_barcode)
    print(f"Count single barcode: {single_count}")
