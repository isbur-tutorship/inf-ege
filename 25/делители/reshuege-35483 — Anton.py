# reshuege-35483 — Anton
for n in range(35000000, 40000001):
    x = n
    while x % 2 == 0:
        x /= 2

    p = x ** 0.25
    if p == int(p):
        if all(p % i != 0 for i in range(2, int(p**0.5)+1))):
            print(n)