# reshuege-35999 — бойся тупого перебора
for m in range(2, 40, 2):
    for n in range(1, 40, 2):
        N = 2**m * 3**n
        if N >= 200000000 and N < 400000001:
            print(N)
