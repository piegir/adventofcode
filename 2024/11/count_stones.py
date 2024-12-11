from data import raw_data
from functools import lru_cache


@lru_cache(maxsize=None)
def split_stone(stone, number_of_blinks_left):
    if number_of_blinks_left == 0:
        return 1
    if stone == "0":
        return split_stone("1", number_of_blinks_left - 1)
    if len(stone) % 2 == 0:
        first_half = stone[:len(stone) // 2]
        second_half = stone[len(stone) // 2:]
        return split_stone(str(
            int(first_half)), number_of_blinks_left - 1) + split_stone(
                str(int(second_half)), number_of_blinks_left - 1)
    return split_stone(str(int(stone) * 2024), number_of_blinks_left - 1)


# number_of_blinks = 25
number_of_blinks = 75
stones = [num for num in raw_data]
stone_count = sum(
    [split_stone(stone_str, number_of_blinks) for stone_str in stones])
print(stone_count)
