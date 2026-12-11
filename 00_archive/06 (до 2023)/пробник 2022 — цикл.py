# пробник 2022 — цикл
# Задача 6 пробника 2022

def f(s):
    s = s // 10
    n = 1
    while s < 51:
        s = s + 5
        n = n * 2
    return n

for i in range (1, 1000):
    print(i, f(i))