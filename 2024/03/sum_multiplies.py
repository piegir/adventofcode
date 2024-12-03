from data import all_tuples

result = sum([tup[0] * tup[1] for tup in all_tuples])

print(result)
