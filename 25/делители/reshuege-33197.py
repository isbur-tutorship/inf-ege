# reshuege-33197
for n in range(10**6, 2*10**6 + 1):
    diffs = []
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            a = i
            b = n // i
            if b-a <= 100:
                diffs.append(b-a)

    if len(diffs) >= 3:
        print(n)