import operator
from collections import deque

with open("data.txt", "r") as f:
    raw_data = f.read()

splits = raw_data.split("\n\n")
raw_wire_states = [row for row in splits[0].split("\n") if row != ""]
raw_gates_logic = [row for row in splits[1].split("\n") if row != ""]

wire_states = {}
for raw_wire_state in raw_wire_states:
    parts = raw_wire_state.split(": ")
    wire_states[parts[0]] = int(parts[1])


class Gate:

    def __init__(self, in_1, in_2, out, op_string):
        self.in_1 = in_1
        self.in_2 = in_2
        self.out = out
        self.op_string = op_string
        self.op = {
            "AND": operator.and_,
            "OR": operator.or_,
            "XOR": operator.xor,
        }[self.op_string]

    def __str__(self):
        return f"{self.in_1} {self.op_string} {self.in_2} -> {self.out}"

    def __repr__(self):
        return self.__str__()


gates = deque()
for raw_gate_logic in raw_gates_logic:
    parts = raw_gate_logic.split(" ")
    gates.append(Gate(parts[0], parts[2], parts[4], parts[1]))
