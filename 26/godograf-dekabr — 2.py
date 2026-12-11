f = open("26_godograf-dekabr.txt", "r")
N, M = [int(s) for s in f.readline().split()]
A = f.readlines()
f.close()

for i in range(len(A)):
    cost, letter = A[i].split()
    cost = int(cost)
    A[i] = [cost, letter]

for i in range(len(A)-1):
    for j in range(len(A)-1):
        if A[j][0] > A[j+1][0]:
            A[j], A[j+1] = A[j+1], A[j]
            # a, b = c, d

# File output:
# [f.write(" ".join([str(s) for s in x])+"\n") for x in A]

s = 0
i = 0
while s <= M:
    s += A[i][0]