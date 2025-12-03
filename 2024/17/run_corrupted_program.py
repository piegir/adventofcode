program = [2, 4, 1, 2, 7, 5, 1, 3, 4, 3, 5, 5, 0, 3, 3, 0]


def out_based_on_a(a):
    first_b = a % 8
    second_b = first_b ^ 2
    first_c = a // (2**second_b)
    third_b = second_b ^ 3
    fourth_b = third_b ^ first_c
    return_value = fourth_b % 8
    return return_value


def run_program(a):
    result = []
    while a != 0:
        result.append(out_based_on_a(a))
        a = a // 8
    return result
