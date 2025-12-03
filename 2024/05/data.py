with open("data.txt", "r") as f:
    raw_data = f.read()

parts = raw_data.split("\n\n")
page_ordering = [
    list(map(int, line.split("|"))) for line in parts[0].split("\n")
    if line != ""
]
page_ordering_dict = {}
for order in page_ordering:
    if order[0] not in page_ordering_dict.keys():
        page_ordering_dict[order[0]] = [order[1]]
    else:
        page_ordering_dict[order[0]].append(order[1])
pages_to_produce = [
    list(map(int, line.split(","))) for line in parts[1].split("\n")
    if line != ""
]
