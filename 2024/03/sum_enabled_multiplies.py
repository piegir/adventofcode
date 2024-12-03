from data import enabled_tuples

result = sum([tup[0] * tup[1] for tup in enabled_tuples])

print(result)
