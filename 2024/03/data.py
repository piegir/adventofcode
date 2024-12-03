import re

with open("data.txt", "r") as f:
    raw_data = f.read()

to_process = raw_data.split("don't()")
enabled = [to_process[0]]
to_process = to_process[1:]
for part in to_process:
    if part.find("do()") < 0:
        continue
    enabled.append("".join(part.split("do()")[1:]))
enabled_data = "".join(enabled)

find_mul = r"((mul\()([0-9]+)(,)([0-9]+)(\)))"
all_filtered_data = [group[0] for group in re.findall(find_mul, raw_data)]
enabled_filtered_data = [
    group[0] for group in re.findall(find_mul, enabled_data)
]

all_tuples = [
    list(map(int,
             filtered_line.split("(")[-1].split(")")[0].split(",")))
    for filtered_line in all_filtered_data
]
enabled_tuples = [
    list(map(int,
             filtered_line.split("(")[-1].split(")")[0].split(",")))
    for filtered_line in enabled_filtered_data
]
