with open("data.txt", "r") as f:
    lines = f.readlines()

current_number = 50
password = 0

for line in lines:
    sign = 1 if line[0] == "R" else -1
    shift = int(line[1:])
    if shift > 98:
        print("========================================================")
    previous_number = current_number
    temp_number = current_number + sign * shift
    print(f"{line.strip()}: Going from {current_number} to {temp_number}")
    current_number = (temp_number) % 100
    if temp_number > 0:
        zeros_crossed = int(temp_number / 100)
    else:
        if previous_number == 0:
            zeros_crossed = abs(int(temp_number / 100))
        else:
            zeros_crossed = abs(int(temp_number / 100)) + 1
    password += zeros_crossed
    print(f"Crossed zero {zeros_crossed} times")
    print(f"Now at {current_number}")

print(password)
