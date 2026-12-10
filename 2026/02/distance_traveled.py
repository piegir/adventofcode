import numpy as np
with open("data.txt", "r") as f:
    input_program = f.read().strip()

waypoint_order = "roygbv"


def compute_distance(program):
    two_stretches = waypoint_order + waypoint_order
    total_distance = 0
    current_location = 0
    for next_waypoint in program:
        waypoints_ahead = two_stretches[current_location + 1:]
        distance_to_next = waypoints_ahead.find(next_waypoint) + 1
        total_distance += distance_to_next
        current_location = waypoint_order.find(next_waypoint)

    return total_distance


def maximize_program(program):
    priority_order = waypoint_order[0] + waypoint_order[-1:0:-1]
    uniq = np.unique_counts(list(program))
    uniq_dict = {
        waypoint: count
        for waypoint, count in zip(uniq.values, uniq.counts)
    }
    maximized_program = ""
    for waypoint in priority_order:
        if waypoint not in uniq_dict:
            continue
        maximized_program += waypoint * uniq_dict[waypoint]
    return maximized_program


print(f"Distance traveled with program: {compute_distance(input_program)}")

maximized_input_program = maximize_program(input_program)
print(
    f"Distance traveled with maximized program: {compute_distance(maximized_input_program)}"
)
