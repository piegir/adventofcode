with open("data.txt", "r") as f:
    raw_data = f.readlines()
codes = [row.strip() for row in raw_data if row != ""]
