from data import Gate


def run_gates_logic(wire_states, gates):
    while gates:
        current_gate: Gate = gates.popleft()

        if current_gate.in_1 in wire_states.keys(
        ) and current_gate.in_2 in wire_states.keys():
            state_1 = wire_states[current_gate.in_1]
            state_2 = wire_states[current_gate.in_2]
            wire_states[current_gate.out] = current_gate.op(state_1, state_2)
        else:
            gates.append(current_gate)

    interesting_wires = sorted(
        [wire for wire in wire_states if wire.startswith("z")])

    final_number = sum([
        int(wire_states[wire]) * (2**power)
        for power, wire in enumerate(interesting_wires)
    ])
    return final_number
