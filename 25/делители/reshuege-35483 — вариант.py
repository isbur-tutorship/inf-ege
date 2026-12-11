# reshuege-35483 — вариант
for n in range(35000000, 40000001):
    counter = 0
    for i in range(1, int(n ** 0.5) + 1):
        if n % i == 0:
            if i % 2 == 1:
                #print(i)
                counter += 1
            j = n // i
            if i != j and j % 2 == 1:
                #print(j)
                counter += 1
        if counter > 5:
            break
    if counter == 5:
        print("#"*40)
        print(n)