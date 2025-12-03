from keypads import numeric_keypad_locations, direction_keypad_locations
from data import codes
from collections import deque

left_char = "<"
right_char = ">"
down_char = "v"
up_char = "^"
gap_button = ""
activate_button = "A"


def get_all_motions_between_locations(target_row, target_col, current_row,
                                      current_col, gap_row, gap_col):
    if target_row == current_row and target_col == current_col:
        return [""]

    going_right = (target_col - current_col > 0)
    going_down = (target_row - current_row > 0)
    horizontal_direction = right_char if going_right else left_char
    vertical_direction = down_char if going_down else up_char
    horizontal_shift = 1 if going_right else -1
    vertical_shift = 1 if going_down else -1

    all_instructions = []

    locations_to_explore = deque()
    # row, col, path
    locations_to_explore.append([current_row, current_col, ""])

    while locations_to_explore:
        [row, col, instructions] = locations_to_explore.popleft()
        for moving_vertical in [True, False]:
            new_row, new_col = (row + vertical_shift,
                                col) if moving_vertical else (row, col +
                                                              horizontal_shift)
            new_instructions = instructions + (vertical_direction
                                               if moving_vertical else
                                               horizontal_direction)
            if (new_row - target_row) / vertical_shift > 0 or (
                    new_col - target_col) / horizontal_shift > 0:
                # If we exceed the position of the target in any direction
                continue
            if new_row == gap_row and new_col == gap_col:
                continue
            if new_row == target_row and new_col == target_col:
                all_instructions.append(new_instructions)
                continue

            locations_to_explore.append((new_row, new_col, new_instructions))
    return all_instructions


def get_all_motions_between_buttons(target_button, current_button, keypad):
    current_location = keypad[current_button]
    target_location = keypad[target_button]
    gap_location = keypad[gap_button]
    all_instructions = get_all_motions_between_locations(
        target_location[0], target_location[1], current_location[0],
        current_location[1], gap_location[0], gap_location[1])
    return all_instructions


def get_all_instructions_to_press_button(target_button, current_button,
                                         keypad):
    all_instructions = get_all_motions_between_buttons(target_button,
                                                       current_button, keypad)
    return [instruction + activate_button for instruction in all_instructions]


def get_all_instructions_for_sequence(sequence, keypad_locations):
    previous_button = str(activate_button)
    all_sequence_instructions = [""]
    for button in sequence:
        all_button_instructions = get_all_instructions_to_press_button(
            button, previous_button, keypad_locations)
        previous_button = str(button)

        # Store all possible instructions
        temp_sequence_instructions = []
        for sequence_instructions in all_sequence_instructions:
            for button_instructions in all_button_instructions:
                temp_sequence_instructions.append(sequence_instructions +
                                                  button_instructions)
        all_sequence_instructions = list(temp_sequence_instructions)
    return all_sequence_instructions


def get_all_final_instructions(desired_code, control_keypads):
    all_current_goals = [desired_code]
    for layer_keypad_locations in control_keypads:
        temp_current_goals = []
        for current_goal in all_current_goals:
            all_layer_instructions = get_all_instructions_for_sequence(
                current_goal, layer_keypad_locations)
            for layer_instructions in all_layer_instructions:
                temp_current_goals.append(layer_instructions)
        all_current_goals = list(temp_current_goals)
    final_instructions = all_current_goals
    return final_instructions


def main():
    interaction_types = [
        numeric_keypad_locations, direction_keypad_locations,
        direction_keypad_locations
    ]

    total_count = 0
    for code in codes:
        all_human_instructions = get_all_final_instructions(
            code, interaction_types)
        complexity = min(
            [len(instructions) for instructions in all_human_instructions])
        total_count += int(code[:-1]) * complexity
    print(total_count)


if __name__ == '__main__':
    main()
