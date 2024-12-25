from data import keys_as_numbers, locks_as_numbers
import numpy as np

valid_pair_counts = 0
lock_size = 6
for key in keys_as_numbers:
    for lock in locks_as_numbers:
        if np.all(key + lock <= lock_size + 1):
            valid_pair_counts += 1

print(valid_pair_counts)
