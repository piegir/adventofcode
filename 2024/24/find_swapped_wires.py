from data import wire_states, gates
from run_gates_logic import run_gate_logic, run_gates_logic, filter_wires_starting_with, compute_number_from_wires
import numpy as np
from itertools import combinations, permutations
import pickle


def find_dependent_gates(wire):
    for gate in list(gates):
        if wire == gate.out:
            return [gate] + find_dependent_gates(
                gate.in_1) + find_dependent_gates(gate.in_2)
    return []


x_wires = filter_wires_starting_with(wire_states, "x")
y_wires = filter_wires_starting_with(wire_states, "y")

x_number = compute_number_from_wires(x_wires)
y_number = compute_number_from_wires(y_wires)
expected_z_number = x_number + y_number

expected_z_number_string = "{0:b}".format(expected_z_number)

wrong_states = run_gates_logic(wire_states, gates)

interesting_wires = filter_wires_starting_with(wrong_states, "z")
wrong_number = compute_number_from_wires(interesting_wires)
wrong_number_string = "{0:b}".format(wrong_number)

wrong_zs = [
    i for i in range(len(wrong_number_string))
    if wrong_number_string[-i - 1] != expected_z_number_string[-i - 1]
]

print(f"Real:  {expected_z_number_string}")
print(f"Wrong: {wrong_number_string}")
print("Diff:  " + "".join(
    [("." if exp == wro else ("-" if exp == "1" and wro == "0" else "+"))
     for exp, wro in zip(expected_z_number_string, wrong_number_string)]))

wrong_zs_names = [f"z{str(n).zfill(2)}" for n in wrong_zs]
print(f"All wires that need to be changed: {wrong_zs_names}")


def find_impacting_wires(end_wire):
    for current_gate in list(gates):
        if end_wire == current_gate.out:
            temp = []
            for modified_in in [current_gate.in_1, current_gate.in_2]:
                if modified_in.startswith("x") or modified_in.startswith("y"):
                    continue
                altered_states = wrong_states.copy()
                altered_states[modified_in] = int(
                    not altered_states[modified_in])
                run_gate_logic(current_gate, altered_states)
                if altered_states[current_gate.out] != wrong_states[
                        current_gate.out]:
                    temp += [
                        f"{modified_in}_to_{altered_states[modified_in]}"
                    ] + find_impacting_wires(modified_in)
            return temp
    return []


wire_fixing_changes = {}
# wire_fixing_changes = {wrong_z: {} for wrong_z in wrong_zs_names}
all_impacting_wires_to_0 = []
all_impacting_wires_to_1 = []
for wrong_z in wrong_zs_names:
    impacting_wires = find_impacting_wires(wrong_z)
    impacting_wires = [f"{wrong_z}_to_{int(not wrong_states[wrong_z])}"
                       ] + impacting_wires
    print(f"{wrong_z}: {impacting_wires}")
    impacting_wires_to_0 = [w for w in impacting_wires if w.endswith("0")]
    impacting_wires_to_1 = [w for w in impacting_wires if w.endswith("1")]
    # wire_fixing_changes[wrong_z][0] = impacting_wires_to_0
    # wire_fixing_changes[wrong_z][1] = impacting_wires_to_1
    wire_fixing_changes[wrong_z] = set(impacting_wires)
    all_impacting_wires_to_0 += impacting_wires_to_0
    all_impacting_wires_to_1 += impacting_wires_to_1

all_impacting_wires_to_0 = [
    str(s) for s in np.unique(all_impacting_wires_to_0)
]
all_impacting_wires_to_1 = [
    str(s) for s in np.unique(all_impacting_wires_to_1)
]
all_impacting_wires_to_1.remove("z06_to_1")
wire_fixing_changes.pop("z06")

print(sorted(all_impacting_wires_to_0))
print(sorted(all_impacting_wires_to_1))


def find_impacted_wires(start_wire):
    temp = []
    altered_states = wrong_states.copy()
    altered_states[start_wire] = int(not altered_states[start_wire])
    for current_gate in list(gates):
        if start_wire == current_gate.in_1 or start_wire == current_gate.in_2:
            run_gate_logic(current_gate, altered_states)
            if altered_states[current_gate.out] != wrong_states[
                    current_gate.out]:
                temp += [
                    f"{current_gate.out}_to_{altered_states[current_gate.out]}"
                ] + find_impacting_wires(current_gate.out)
            return temp
    return temp


for impacting_wire_info in all_impacting_wires_to_0:
    impacting_wire = impacting_wire_info.split("_")[0]
    print(impacting_wire)
    print(find_impacted_wires(impacting_wire))
