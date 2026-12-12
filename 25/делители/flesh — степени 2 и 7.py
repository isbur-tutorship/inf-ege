# flesh — N = 2^m * 7^n
a = []
for m in range(1,31,2):
    for n in range(0,11,2):
        N = 2**m * 7**n
        if 10**8<=N<= 3 * 10**8:
            a.append([N, m+n])

a.sort()
[print(x) for x in a]

