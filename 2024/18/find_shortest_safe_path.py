from data import coordinates, fill_array_with_falling_bytes
import numpy as np
from bfs import explore_array_bfs

width, height = 71, 71
total_byte_count = 1024
memory_space = np.full((width, height), ".")
fill_array_with_falling_bytes(memory_space, coordinates, total_byte_count)

best_step_count = explore_array_bfs(memory_space)
print(best_step_count)
