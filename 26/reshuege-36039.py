# reshuege-36039
f = open("26_36039.txt")
S, N = [int(x) for x in f.readline().split()]
A = [int(x) for x in f.readlines()]
f.close()

A.sort()

cs = 0
i_last = 0
for i in range(N):
    if cs + A[i] < S:
        cs += A[i]
        i_last = i
    else:
        break

i_max = i_last
for i in range(i_last + 1, N):
    if cs - A[i-1] + A[i] < S:
        cs = cs - A[i-1] + A[i]
        i_max = i

print(i_last + 1, A[i_max])