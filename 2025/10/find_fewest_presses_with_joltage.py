import numpy as np
from scipy.optimize import LinearConstraint, milp
from parse_data import parse_line


def find_fewest_presses_with_joltage(buttons, joltages):
    # Use Mixed-Integer Linear Programming to solve integer combination of buttons
    buttons_t = buttons.transpose()
    joltages_t = joltages.transpose()
    # The goal is to minimize the number of button presses (maximize -objective) for integer values
    objective = np.ones((len(buttons)))
    integrality = np.ones_like(objective)
    # Constraints are to be exactly at the joltages (lower and upper bound)
    constraints = LinearConstraint(buttons_t, lb=joltages_t, ub=joltages_t)
    res = milp(c=objective, constraints=constraints, integrality=integrality)
    solution = np.round(res.x).astype(int)
    outcome = np.dot(buttons_t, solution)
    if not np.allclose(outcome, joltages_t):
        print("No solution????")
    return sum(solution)


def main():
    with open("data.txt", "r") as f:
        lines = [line for line in f.read().split("\n") if line != ""]

    total_presses = 0
    for line in lines:
        _, buttons, joltages = parse_line(line)
        total_presses += find_fewest_presses_with_joltage(buttons, joltages)
    print(total_presses)


if __name__ == "__main__":
    main()
