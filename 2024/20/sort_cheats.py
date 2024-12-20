from data import map_array, print_map
import numpy as np
from bfs import explore_array_bfs

start_character = "S"
wall_character = "#"
track_character = "."

starting_position = np.array(np.where(map_array == start_character))

original_map = map_array.copy()
original_race_time = explore_array_bfs(original_map, starting_position[0],
                                       starting_position[1])
print(original_race_time)

where_track = (map_array != wall_character)
track_above = np.vstack(
    [np.zeros((1, where_track.shape[1])), where_track[:-1, :]])
track_below = np.vstack(
    [where_track[1:, :],
     np.zeros((1, where_track.shape[1]))])

track_right = np.hstack(
    [where_track[:, 1:],
     np.zeros((where_track.shape[0], 1))])
track_left = np.hstack(
    [np.zeros((where_track.shape[0], 1)), where_track[:, :-1]])

useful_cheats = (((track_above * track_below) + (track_left * track_right)) *
                 (map_array == wall_character)) > 0

useful_cheat_locations = np.array(np.where(useful_cheats)).transpose()

interesting_cheats = []
for cheat_count, cheat_location in enumerate(useful_cheat_locations):
    print(
        f"Processing cheat number {cheat_count} out of {len(useful_cheat_locations)}"
    )
    cheated_map = map_array.copy()
    cheated_map[cheat_location[0], cheat_location[1]] = track_character
    cheated_race_time = explore_array_bfs(cheated_map, starting_position[0],
                                          starting_position[1])
    if original_race_time - cheated_race_time >= 100:
        cheat = (original_race_time - cheated_race_time,
                 int(cheat_location[0]), int(cheat_location[1]))
        print(cheat)
        interesting_cheats.append(cheat)

print(len(interesting_cheats))
