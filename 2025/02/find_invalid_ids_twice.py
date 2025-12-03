from math import log10

with open("data.txt", "r") as f:
    raw_text = f.read()

ranges = [[limit for limit in raw_range.split("-")]
          for raw_range in raw_text.strip().split(",")]
invalid_ids = []

for limits in ranges:
    lower_bound = limits[0]
    upper_bound = limits[1]
    lower_digits = int(log10(int(lower_bound)) + 1)
    upper_digits = int(log10(int(upper_bound)) + 1)

    for even_digits in range(lower_digits, upper_digits + 1):
        if even_digits % 2 != 0:
            continue
        even_range = [
            max(int(lower_bound), 10**(even_digits - 1)),
            min(int(upper_bound), 10**(even_digits) - 1)
        ]
        even_range_str = [str(even_range[0]), str(even_range[1])]
        lower_range_str = even_range_str[0]
        upper_range_str = even_range_str[1]

        lower_id_range_left = int(
            lower_range_str[:int(len(lower_range_str) / 2)])
        upper_id_range_left = int(
            upper_range_str[:int(len(upper_range_str) / 2)])
        lower_id_range_right = int(
            lower_range_str[int(len(lower_range_str) / 2):])
        upper_id_range_right = int(
            upper_range_str[int(len(upper_range_str) / 2):])

        if upper_id_range_right < upper_id_range_left:
            upper_id_range_left -= 1
        if lower_id_range_left < lower_id_range_right:
            lower_id_range_left += 1
        lower_id_range_right = lower_id_range_left
        upper_id_range_right = upper_id_range_left

        half_id_range_left = list(
            range(lower_id_range_left, upper_id_range_left + 1))
        half_id_range_right = list(
            range(lower_id_range_right, upper_id_range_right + 1))

        for half_id in half_id_range_left:
            if half_id in half_id_range_right:
                invalid_id = int(str(half_id) + str(half_id))
                invalid_ids.append(invalid_id)

print(sum(invalid_ids))
