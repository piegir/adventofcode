from collections import deque

wall_character = "#"
explored_character = "O"
end_character = "E"


def explore_array_bfs(map_array, start_row, start_col):
    locations_to_explore = deque()
    map_array[start_row, start_col] = explored_character
    # row, col, path_length
    locations_to_explore.append([start_row, start_col, 0])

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
            if map_array[new_row, new_col] == end_character:
                return path_length + 1

            map_array[new_row, new_col] = explored_character
            locations_to_explore.append((new_row, new_col, path_length + 1))
    return -1
