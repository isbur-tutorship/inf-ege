# kompege-3883
def f(N):
    N = bin(N)[2:]
    if N[len(N) - 1] == "1":
        N = "1" + N + "00"
    else:
        N = "11" + N + "0"
    N = int(N, 2)
    return N

A = []
counter = 0
for N in range(1, 256):
    a = f(N)
    if a in A:
        counter += 1
    A.append(a)

print(counter)