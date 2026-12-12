# flesh-3
counterN = 0
numbers = []
n = 9*10**6
while counterN < 5:
    n += 1
    counterD = 0
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            if i != n**0.5:
                counterD += 2
            else:
                counterD += 1
    if counterD < 3:
        counterN += 1
        print(n)
        numbers.append(n-9*10**6)

print(*numbers)

