from keypads import numeric_keypad_locations, direction_keypad_locations
from data import codes

left_char = "<"
right_char = ">"
down_char = "v"
up_char = "^"
gap_button = ""
activate_button = "A"


def go_to(target_row, target_col, current_row, current_col, gap_row, gap_col):
    num_shift_horizontal = abs(target_col - current_col)
    num_shift_vertical = abs(target_row - current_row)
    going_right = (target_col - current_col > 0)
    going_down = (target_row - current_row > 0)
    horizontal_direction = right_char if going_right else left_char
    vertical_direction = down_char if going_down else up_char

    if gap_col == target_col or gap_row == current_row:
        # Go vertical first
        final_direction = num_shift_vertical * vertical_direction + num_shift_horizontal * horizontal_direction
    else:
        final_direction = num_shift_horizontal * horizontal_direction + num_shift_vertical * vertical_direction

    return final_direction


def go_to_button(target_button, current_button, keypad):
    current_location = keypad[current_button]
    target_location = keypad[target_button]
    gap_location = keypad[gap_button]
    instructions = go_to(target_location[0], target_location[1],
                         current_location[0], current_location[1],
                         gap_location[0], gap_location[1])
    return instructions


def go_to_button_and_press(target_button, current_button, keypad):
    instructions = go_to_button(target_button, current_button, keypad)
    return instructions + activate_button


def get_instructions_for_sequence(sequence, keypad_locations):
    previous_button = str(activate_button)
    sequence_instructions = ""
    for button in sequence:
        sequence_instructions += go_to_button_and_press(
            button, previous_button, keypad_locations)
        previous_button = str(button)
    return sequence_instructions


def get_final_instructions(desired_code, control_keypads):
    current_goal = desired_code
    for layer_keypad_locations in control_keypads:
        layer_instructions = get_instructions_for_sequence(
            current_goal, layer_keypad_locations)
        current_goal = str(layer_instructions)
    final_instructions = current_goal
    return final_instructions


def main():
    interaction_types = [
        numeric_keypad_locations, direction_keypad_locations,
        direction_keypad_locations
    ]

    total_count = 0
    for code in codes:
        human_instructions = get_final_instructions(code, interaction_types)
        complexity = len(human_instructions)
        total_count += int(code[:-1]) * complexity
    print(total_count)


if __name__ == '__main__':
    main()
