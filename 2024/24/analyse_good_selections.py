import pickle

##
with open("good_selections.txt", 'rb') as fp:
    good_selections = pickle.load(fp)

with open(f"wire_fixing_changes.txt", "rb") as fp:
    wire_fixing_changes = pickle.load(fp)

wire_fixing_changes.pop("z06")
filtered_selections = []
for i, selection in enumerate(good_selections):
    print(i, len(good_selections))
    good = True
    for z, imp_w in wire_fixing_changes.items():
        inter = selection.intersection(imp_w)
        if not bool(inter):
            good = False
            break
        if len(inter) % 2 == 0:
            good = False
            break
    if not good:
        continue
    filtered_selections.append(selection)

print(filtered_selections)
print(len(filtered_selections))
