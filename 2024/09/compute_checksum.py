from data import raw_data


def generate_disk_map(data):
    disk_map = []
    count = 0
    for value in data:
        if count % 2 == 0:
            disk_map += [str(count // 2)] * int(value)
        else:
            disk_map += ["."] * int(value)
        count += 1
    return disk_map


def find_last_number_index(s):
    last_index = 0
    for i in range(len(s)):
        if s[i] != ".":
            last_index = i
    return last_index


def find_first_free_index(s):
    for i in range(len(s)):
        if s[i] == ".":
            return i


def move_blocks(disk_map):
    free_count = disk_map.count(".")
    expected_end = ["."] * free_count
    edited_map = disk_map
    while edited_map[-free_count:] != expected_end:
        fi = find_first_free_index(edited_map)
        li = find_last_number_index(edited_map)
        edited_map[fi], edited_map[li] = edited_map[li], edited_map[fi]
    return edited_map


def compute_checksum(disk_map):
    return sum([
        i * int(disk_map[i]) for i in range(len(disk_map))
        if disk_map[i] != "."
    ])


file_map = generate_disk_map(raw_data)
edited_map = move_blocks(file_map)
result = compute_checksum(edited_map)
print(result)
