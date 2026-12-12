# reshuege-35483 — Anton — вариант
for n in range(35000000, 40000001):
    A = []
    counter = 0
    for i in range(1, int((n**0.5))):
        if n % i == 0 and i % 2 == 1:
            A.append(i)
            counter += 1
        if n % i == 0 and (n // i) % 2 == 1:
            counter += 1
            A.append(n // i)
        #if counter > 5:
        #    break
    if counter == 5:
        print(n, A)