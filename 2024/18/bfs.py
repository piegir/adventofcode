from collections import deque

wall_character = "#"
explored_character = "O"


def explore_array_bfs(map_array):
    locations_to_explore = deque()
    map_array[0, 0] = explored_character
    # row, col, path_length
    locations_to_explore.append([0, 0, 0])

    while locations_to_explore:
        [row, col, path_length] = locations_to_explore.popleft()

        for new_row, new_col in [(row, col + 1), (row, col - 1),
                                 (row + 1, col), (row - 1, col)]:
            if new_row < 0 or new_row >= map_array.shape[
                    0] or new_col < 0 or new_col >= map_array.shape[1]:
                continue
            if map_array[new_row, new_col] == wall_character:
                continue
            if map_array[new_row, new_col] == explored_character:
                continue
            if new_row == map_array.shape[
                    0] - 1 and new_col == map_array.shape[1] - 1:
                return path_length + 1

            map_array[new_row, new_col] = explored_character
            locations_to_explore.append((new_row, new_col, path_length + 1))
    return -1
