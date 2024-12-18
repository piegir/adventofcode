register_A = 64584136
register_B = 0
register_C = 0

program = [2, 4, 1, 2, 7, 5, 1, 3, 4, 3, 5, 5, 0, 3, 3, 0]


def combo_operand(operand):
    return_dict = {
        0: 0,
        1: 1,
        2: 2,
        3: 3,
        4: register_A,
        5: register_B,
        6: register_C,
        7: ValueError("Wrong Number"),
    }
    return return_dict[operand]


def adv(operand):
    global register_A
    register_A = register_A // (2**combo_operand(operand))
    return []


def bxl(operand):
    global register_B
    register_B ^= operand
    return []


def bst(operand):
    global register_B
    register_B = combo_operand(operand) % 8
    return []


def jnz(operand):
    if register_A != 0:
        return None
    return []


def bxc(operand):
    global register_B
    register_B ^= register_C
    return []


def out(operand):
    return [combo_operand(operand) % 8]


def bdv(operand):
    global register_B
    register_B = register_A // (2**combo_operand(operand))
    return []


def cdv(operand):
    global register_C
    register_C = register_A // (2**combo_operand(operand))
    return []


def run_instruction(prog, index):
    if index >= len(prog):
        return []
    opcode = prog[index]
    operand = prog[index + 1]

    instructions_dict = {
        0: adv,
        1: bxl,
        2: bst,
        3: jnz,
        4: bxc,
        5: out,
        6: bdv,
        7: cdv,
    }
    result = instructions_dict[opcode](operand)
    # print(f"opcode: {opcode}, operand: {operand}, register_A: {register_A}, register_B: {register_B}, register_C: {register_C}")

    if opcode == 3 and result is None:
        return run_instruction(prog, operand)
    else:
        return result + run_instruction(prog, index + 2)


print(",".join([str(val) for val in run_instruction(program, 0)]))
