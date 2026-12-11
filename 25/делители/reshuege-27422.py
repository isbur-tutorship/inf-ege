# reshuege-27422
for x in range(174457, 174506):
    counter = 0
    A = []
    for i in range(2, x):
        if x % i == 0:
            counter += 1
            A.append(i)
    if counter == 2:
        print(*A)