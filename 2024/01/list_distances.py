import numpy as np
from data import first_list, second_list

first_list_sorted = np.sort(first_list)
second_list_sorted = np.sort(second_list)

distances = np.abs(first_list_sorted - second_list_sorted)

total_distance = np.sum(distances)
print(total_distance)
