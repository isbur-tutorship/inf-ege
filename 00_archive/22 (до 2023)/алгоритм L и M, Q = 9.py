# алгоритм L и M, Q = 9
def F(x):
    Q = 9
    L = 0
    while x >= Q:
        L = L + 1
        x = x - Q
    M = x
    if M < L:
        M = L
        L = x
    return [L, M]


for i in range(100000):
    L, M = F(i)
    if L == 4 and M == 5:
        print(i, L, M)