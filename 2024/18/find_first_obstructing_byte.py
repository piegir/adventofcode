import numpy as np
from data import coordinates, fill_array_with_falling_bytes
from bfs import explore_array_bfs

width, height = 71, 71

for total_byte_count in range(1024, len(coordinates)):
    memory_space = np.full((width, height), ".")
    fill_array_with_falling_bytes(memory_space, coordinates, total_byte_count)
    best_step_count = explore_array_bfs(memory_space)
    if best_step_count == -1:
        obstructing_byte = coordinates[total_byte_count - 1]
        print(f"{obstructing_byte[0]},{obstructing_byte[1]}")
        break
