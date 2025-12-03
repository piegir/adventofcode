from math import log10, sqrt
from numpy import unique

with open("data.txt", "r") as f:
    raw_text = f.read()

ranges = [[limit for limit in raw_range.split("-")]
          for raw_range in raw_text.strip().split(",")]
invalid_ids = []

for limits in ranges:
    lower_bound = limits[0]
    upper_bound = limits[1]

    # Check for at least two repeats
    n_digits_lower = max(len(lower_bound), 2)
    n_digits_upper = len(upper_bound)

    for n_digits in range(n_digits_lower, n_digits_upper + 1):
        divisors = [
            div for div in range(1,
                                 int(sqrt(n_digits)) + 1)
            if (n_digits % div) == 0
        ]
        divisors_complete = unique(
            divisors + [int(n_digits / div) for div in divisors if div != 1])

        range_n_digits = [
            max(int(lower_bound), 10**(n_digits - 1)),
            min(int(upper_bound), 10**n_digits - 1)
        ]
        range_lower_bound_str = str(range_n_digits[0])
        range_upper_bound_str = str(range_n_digits[1])
        for sub_digits in divisors_complete:
            sub_digits_lower_bound = range_lower_bound_str[:sub_digits]
            sub_digits_upper_bound = range_upper_bound_str[:sub_digits]
            for pattern in range(int(sub_digits_lower_bound),
                                 int(sub_digits_upper_bound) + 1):
                potential_id = int(str(pattern) * int(n_digits / sub_digits))
                if potential_id < range_n_digits[
                        0] or potential_id > range_n_digits[1]:
                    continue
                invalid_ids.append(potential_id)

invalid_ids = unique(invalid_ids)
print(sum(invalid_ids))
