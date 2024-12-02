def parse_file(file_path):
    with open(file_path, "r") as f:
        lines = f.readlines()
    array = [list(map(int, line.split(" "))) for line in lines]
    return array
