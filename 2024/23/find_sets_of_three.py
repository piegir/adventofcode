from data import computer_pairs

computer_connections = {}
for computer_pair in computer_pairs:
    if computer_pair[0] in computer_connections.keys():
        computer_connections[computer_pair[0]].append(computer_pair[1])
    else:
        computer_connections[computer_pair[0]] = [computer_pair[1]]

    if computer_pair[1] in computer_connections.keys():
        computer_connections[computer_pair[1]].append(computer_pair[0])
    else:
        computer_connections[computer_pair[1]] = [computer_pair[0]]

triple_sets = set()
for first_computer in computer_connections.keys():
    computers_connected_first = frozenset(computer_connections[first_computer])
    for second_computer in computers_connected_first:
        connected_computers_second = frozenset(
            computer_connections[second_computer])
        common_connections = list(
            computers_connected_first.intersection(connected_computers_second))
        if len(common_connections) >= 1:
            for common_connection in common_connections:
                triple_set = {common_connection}
                triple_set.add(first_computer)
                triple_set.add(second_computer)
                triple_sets.add(frozenset(triple_set))

t_triples_count = 0
for computer_group in triple_sets:
    computer_group_list = list(computer_group)
    if computer_group_list[0].startswith("t") or computer_group_list[
            1].startswith("t") or computer_group_list[2].startswith("t"):
        t_triples_count += 1
print(t_triples_count)
