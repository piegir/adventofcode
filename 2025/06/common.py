import numpy as np


def sum_or_prod_array(arr):
    numbers = np.array(arr[:-1], dtype=int)
    operator = arr[-1]
    if operator == "*":
        return np.prod(numbers)
    if operator == "+":
        return np.sum(numbers)
