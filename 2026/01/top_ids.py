from utils.parse_input import parse_file
import numpy as np

input_data = np.array(parse_file("data.txt"))

uniq = np.unique_counts(input_data)

sorted_ids = [
    int(id) for _, id in sorted(zip(uniq.counts, uniq.values), reverse=True)
]

print(f"Product of most common IDs: {np.prod(sorted_ids[:3])}")
print(f"Product of least common IDs: {np.prod(sorted_ids[-3:])}")
