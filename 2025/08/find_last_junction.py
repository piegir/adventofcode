import numpy as np
from utils.parse_input import parse_file

coordinates = np.array(parse_file("data.txt", separator=","))

distances = {
    (i, j): float(np.linalg.norm(coordinates[i] - coordinates[j], ord=2))
    for i in range(len(coordinates))
    for j in range(i + 1, len(coordinates))
}

sorted_distances = sorted(distances.items(), key=lambda x: (x[1], x[0]))

circuits = [{i} for i in range(len(coordinates))]

for pair, distance in sorted_distances:
    circuits_to_join = []
    for circuit in circuits:
        if pair[0] in circuit or pair[1] in circuit:
            circuits_to_join.append(circuit)

    new_circuit = set()
    for circuit_to_join in circuits_to_join:
        circuits.remove(circuit_to_join)
        new_circuit.update(circuit_to_join)
    if len(new_circuit) > 0:
        circuits.append(new_circuit)
    if len(circuits) == 1:
        break

print(coordinates[pair[0]][0] * coordinates[pair[1]][0])
