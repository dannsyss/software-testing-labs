# Функция для вычисления суммы 1 + (1/2)^2 + (1/3)^2 + ... + (1/n)^2
def sum_1(n):
    total = 0
    for i in range(1, n + 1):
        total += (1 / i) ** 2
    return total


# Функция для вычисления суммы 1^n + 2^n + 3^n + ... + m^n
def sum_2(m, n):
    total = 0
    for i in range(1, m + 1):
        total += i**n
    return total
