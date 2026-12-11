# reshuege-37161 — без словарей
f = open("26_37161.txt")
N = int(f.readline())
A = [[int(x) for x in s.split()] for s in f.readlines()]
for i in range(len(A)):
    A[i][1] = -A[i][1]
f.close()

A.sort()
for i in range(1, len(A)):
    if A[i][0] == A[i-1][0]:
        if A[i][1] - A[i - 1][1] == 3:
            r = A[i][0]
            m = -A[i][1] + 1

print(r, m)