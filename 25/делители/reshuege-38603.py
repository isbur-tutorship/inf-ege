# reshuege-38603
counter = 0
n = 700000+1
while counter < 5:
    M = 0
    for i in range(2, n):
        if n % i == 0:
            M = i + n // i
            break
    if M % 10 == 8:
        counter += 1
        print(n, M)
    n += 1