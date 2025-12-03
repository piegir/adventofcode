import numpy as np
from data import first_list, second_list

similarity_scores = [
    element * np.count_nonzero(second_list == element)
    for element in first_list
]
similarity_score = np.sum(similarity_scores)

print(similarity_score)
