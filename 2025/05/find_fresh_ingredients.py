with open("data.txt", "r") as f:
    lines = [line.strip() for line in f.readlines()]

separator_index = lines.index('')
ingredient_ranges = [[int(val) for val in line.split("-")]
                     for line in lines[:separator_index]]
ingredient_ids = [int(line) for line in lines[separator_index + 1:]]


def find_fresh_ingredients():
    fresh_ingredients = []
    for ingredient_id in ingredient_ids:
        for ingredient_range in ingredient_ranges:
            if ingredient_range[0] <= ingredient_id <= ingredient_range[1] + 1:
                fresh_ingredients.append(ingredient_id)
                break

    return len(fresh_ingredients)


def find_all_fresh_ingredients():
    fresh_ingredient_ranges = []
    ranges_to_process = sorted(ingredient_ranges.copy(), key=lambda x: x[0])
    first_range = ranges_to_process.pop(0)
    fresh_ingredient_ranges.append(first_range)
    while ranges_to_process:
        last_range = fresh_ingredient_ranges[-1]
        current_range = ranges_to_process.pop(0)
        if current_range[0] <= last_range[1] <= current_range[1]:
            last_range[1] = current_range[1]
        if current_range[0] > last_range[1]:
            fresh_ingredient_ranges.append(current_range)

    return sum([r[1] - r[0] + 1 for r in fresh_ingredient_ranges])


if __name__ == '__main__':
    print(f"Number of fresh ingredients from list: {find_fresh_ingredients()}")

    print(
        f"Number of possible fresh ingredients: {find_all_fresh_ingredients()}"
    )
