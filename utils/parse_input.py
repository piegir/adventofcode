def parse_file(file_path, separator=" "):
    with open(file_path, "r") as f:
        lines = f.readlines()
    array = [list(map(int, line.split(separator))) for line in lines]
    return array
