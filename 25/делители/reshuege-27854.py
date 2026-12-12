# reshuege-27854
j = 0
for x in range(110203, 110246):
#for x in range(2, 17):
    j += 1
    counter = 0
    A = []
    for i in range(2, x+1):
        if x % i == 0 and i % 2 == 0:
            counter += 1
            A.append(i)
    if counter == 4:
        print(*A)