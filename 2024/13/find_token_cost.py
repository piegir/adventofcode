from data import machines


def find_analytical_solution(button_a_array, button_b_array, prize_array):
    x_a, y_a = button_a_array
    x_b, y_b = button_b_array
    x_p, y_p = prize_array
    a_coefficient = (x_p - x_b * ((y_p - (x_p * y_a / x_a)) /
                                  (y_b - (x_b * y_a / x_a)))) / x_a
    b_coefficient = (y_p - (x_p * y_a / x_a)) / (y_b - (x_b * y_a / x_a))
    error_check = 1e-3
    if abs(a_coefficient - round(a_coefficient)) < error_check and abs(
            b_coefficient - round(b_coefficient)) < error_check:
        return a_coefficient, b_coefficient
    return None


a_cost = 3
b_cost = 1
tokens_spent = 0
for index, (button_a, button_b, prize) in enumerate(machines):
    prize = prize + 10000000000000
    analytical_solution = find_analytical_solution(button_a, button_b, prize)
    if analytical_solution is None:
        continue
    a_count, b_count = analytical_solution
    machine_cost = a_cost * int(round(a_count)) + b_cost * int(round(b_count))
    tokens_spent += machine_cost

print(tokens_spent)
