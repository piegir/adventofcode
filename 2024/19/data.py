with open("data.txt", "r") as f:
    raw_data = f.read()

splits = raw_data.split("\n\n")
available_patterns = splits[0].strip().split(", ")
desired_designs = splits[1].strip().split("\n")
