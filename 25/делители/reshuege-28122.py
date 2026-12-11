# reshuege-28122
for x in range(489421, 489440 + 1):
    counter = 0
    A = []
    for i in range(1, x+1):
        if x % i == 0:
            counter += 1
            A.append(i)
    if counter == 4:
        print(*A)
        