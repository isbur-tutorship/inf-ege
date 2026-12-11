# kompege-devinf-20230502 — вариант
f = open("27_A_devinf-20230502.txt")
k = int(f.readline())
N = int(f.readline())
A = [int(x) for x in f.readlines()]
f.close()

max_sum = 0
for i in range(N):
    for j in range(i + k, N):
        if (A[i] - A[j]) % 2 == 1 and ((A[i] % 26 == 0) or (A[j] % 26 == 0)):
            if A[i] + A[j] > max_sum:
                max_sum = A[i] + A[j]

print(max_sum)

# 1583
