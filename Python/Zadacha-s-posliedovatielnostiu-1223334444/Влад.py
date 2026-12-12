n = 4
counter = 0
for i in range(1, n):
    for a in range(i):
        if counter == n:
            break
        counter += 1
        print(i, end=' ')