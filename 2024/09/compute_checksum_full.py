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


def find_blocks(disk_map):
    data_blocks = {}
    free_blocks = {}
    current_index = 0
    current_character = disk_map[0]
    current_block = []
    for index, character in enumerate(disk_map):
        if character != current_character:
            if current_character == ".":
                free_blocks[current_index] = current_block
            else:
                data_blocks[current_index] = current_block
            current_index = index
            current_character = character
            current_block = [current_character]
        else:
            current_block.append(character)
    if current_character == ".":
        free_blocks[current_index] = current_block
    else:
        data_blocks[current_index] = current_block
    return data_blocks, free_blocks


def move_blocks(disk_map):
    data_blocks, free_blocks = find_blocks(disk_map)
    final_free_blocks = dict(free_blocks)
    final_data_blocks = {}
    for data_index, data_block in list(data_blocks.items())[::-1]:
        final_free_blocks = dict(sorted(final_free_blocks.items()))
        for free_index, free_block in final_free_blocks.items():
            if free_index > data_index:
                final_data_blocks[data_index] = data_block
                break
            if len(free_block) < len(data_block):
                continue
            if len(free_block) == len(data_block):
                final_free_blocks[data_index] = free_block
                final_data_blocks[free_index] = data_block
                del final_free_blocks[free_index]
                break

            final_free_blocks[data_index] = free_block[:len(data_block)]
            final_data_blocks[free_index] = data_block
            final_free_blocks[free_index +
                              len(data_block)] = free_block[len(data_block):]
            del final_free_blocks[free_index]
            break
    return dict(sorted((final_free_blocks | final_data_blocks).items()))


def compute_checksum(disk_map):
    return sum([
        i * int(disk_map[i]) for i in range(len(disk_map))
        if disk_map[i] != "."
    ])


file_map = generate_disk_map(raw_data)
final_blocks = move_blocks(file_map)
edited_map = [char for block in final_blocks.values() for char in block]
result = compute_checksum(edited_map)
print(result)
