with open("data.txt", "r") as f:
    raw_data = f.read()

computer_pairs = [row.split("-") for row in raw_data.split("\n") if row != ""]
