import numpy as np
from utils.parse_input import parse_file

coordinates = np.array(parse_file("data.txt", separator=","))
max_connections = 1000

distances = {
    (i, j): float(np.linalg.norm(coordinates[i] - coordinates[j], ord=2))
    for i in range(len(coordinates))
    for j in range(i + 1, len(coordinates))
}

sorted_distances = sorted(distances.items(), key=lambda x: (x[1], x[0]))

circuits = [{i} for i in range(len(coordinates))]
total_connections = 0
for pair, distance in sorted_distances:
    if total_connections == max_connections:
        break
    circuits_to_join = []
    for circuit in circuits:
        if pair[0] in circuit or pair[1] in circuit:
            circuits_to_join.append(circuit)

    new_circuit = set()
    for circuit_to_join in circuits_to_join:
        circuits.remove(circuit_to_join)
        new_circuit.update(circuit_to_join)
    if len(new_circuit) > 0:
        total_connections += 1
        circuits.append(new_circuit)

non_single_circuits = [c for c in circuits if len(c) > 1]
sorted_circuits = sorted(non_single_circuits,
                         key=lambda x: len(x),
                         reverse=True)
print(sorted_circuits)
print(np.prod([len(c) for c in sorted_circuits[:3]]))
