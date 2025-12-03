import numpy as np
from data import raw_data


def display_area(area, name):
    displayable_area = np.array([[" " for _ in range(area.shape[1])]
                                 for _ in range(area.shape[0])])
    displayable_area[area] = name
    print(displayable_area)


def explore_crop(src_array, row, col, crop_type, explored_map):
    if row < 0 or row >= src_array.shape[
            0] or col < 0 or col >= src_array.shape[1]:
        return
    if src_array[row, col] != crop_type:
        return
    src_array[row, col] = 0

    # Lambda
    explored_map[row, col] = 1

    explore_crop(src_array, row, col + 1, crop_type, explored_map)
    explore_crop(src_array, row, col - 1, crop_type, explored_map)
    explore_crop(src_array, row + 1, col, crop_type, explored_map)
    explore_crop(src_array, row - 1, col, crop_type, explored_map)


def find_all_crops(garden) -> list[tuple[str, np.ndarray]]:
    explored_map = np.zeros(garden.shape, dtype=bool)
    crop_areas = []
    for row in range(garden.shape[0]):
        for col in range(garden.shape[1]):
            if explored_map[row, col]:
                continue

            crop_type = str(garden[row, col])
            previously_explored = explored_map.copy()
            explore_crop(garden, row, col, crop_type, explored_map)
            new_crop_area = (explored_map != previously_explored)
            crop_areas.append((crop_type, new_crop_area))
    return crop_areas


def explore_unique_area(src_array, row, col, explored_map):
    if row < 0 or row >= src_array.shape[
            0] or col < 0 or col >= src_array.shape[1]:
        return
    if src_array[row, col] == 0:
        return
    src_array[row, col] = 0

    # Lambda
    explored_map[row, col] = 1

    explore_unique_area(src_array, row, col + 1, explored_map)
    explore_unique_area(src_array, row, col - 1, explored_map)
    explore_unique_area(src_array, row + 1, col, explored_map)
    explore_unique_area(src_array, row - 1, col, explored_map)


def count_unique_fences(fence_map):
    explored_map = np.zeros(fence_map.shape, dtype=bool)
    unique_fences = 0
    for row in range(fence_map.shape[0]):
        for col in range(fence_map.shape[1]):
            if explored_map[row, col] or not fence_map[row, col]:
                continue
            explore_unique_area(fence_map, row, col, explored_map)
            unique_fences += 1

    return unique_fences


def count_fences(area):
    locations = np.array(np.where(area)).transpose()
    need_fence_bottom = 0 * area
    need_fence_top = 0 * area
    need_fence_right = 0 * area
    need_fence_left = 0 * area

    def need_fence(row, col):
        if row < 0 or row >= area.shape[0] or col < 0 or col >= area.shape[1]:
            return True
        if area[row, col] == 0:
            return True
        return False

    for location in locations:
        need_fence_bottom[location[0],
                          location[1]] = need_fence(location[0] + 1,
                                                    location[1])
        need_fence_top[location[0],
                       location[1]] = need_fence(location[0] - 1, location[1])
        need_fence_right[location[0],
                         location[1]] = need_fence(location[0],
                                                   location[1] + 1)
        need_fence_left[location[0],
                        location[1]] = need_fence(location[0], location[1] - 1)
    fence_count = sum([
        count_unique_fences(fence_map) for fence_map in
        [need_fence_bottom, need_fence_top, need_fence_right, need_fence_left]
    ])
    return fence_count


all_crops = find_all_crops(raw_data)

total_price = 0
for crop_type, crop_area in all_crops:
    crop_area_count = np.count_nonzero(crop_area)
    crop_fence_count = count_fences(crop_area)
    fence_price = crop_area_count * crop_fence_count
    total_price += fence_price
    print(
        f"{crop_type} with price {crop_area_count} * {crop_fence_count} = {fence_price}"
    )

print(total_price)
