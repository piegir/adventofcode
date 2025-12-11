from collections import deque

with open("data.txt", "r") as f:
    lines = [line for line in f.read().split("\n") if line != ""]

devices = {}
for line in lines:
    splits = line.split(": ")
    device_in = splits[0]
    devices_out = splits[1].split(" ")
    devices[device_in] = devices_out

START_DEVICE = "you"
END_DEVICE = "out"

paths = []
paths_to_explore = deque()
paths_to_explore.append([START_DEVICE])
while paths_to_explore:
    current_path = paths_to_explore.popleft()
    next_devices = devices[current_path[-1]]
    if END_DEVICE in next_devices:
        final_path = current_path + [END_DEVICE]
        paths.append(final_path)
        continue

    for device in next_devices:
        if device in current_path:
            # Skip circular path
            continue
        new_path = current_path + [device]
        paths_to_explore.append(new_path)

print(len(paths))
