from data import available_patterns, desired_designs

from functools import lru_cache


@lru_cache(maxsize=None)
def check_design_possible(design):
    if design in available_patterns:
        return True
    for sub_len in range(1, len(design)):
        first_part = design[:sub_len]
        second_part = design[sub_len:]
        if check_design_possible(first_part) and check_design_possible(
                second_part):
            return True
    return False


possible_designs = []
for d in desired_designs:
    possible = check_design_possible(d)
    if possible:
        possible_designs.append(d)
print(len(possible_designs))
