with open("data.txt", "r") as f:
    raw_data = f.readlines()

secret_numbers = [int(row) for row in raw_data if row != ""]
