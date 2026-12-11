# kompege-2049
f = open("9_2049.txt")
#A = [[int(x) for x in s.split()] for s in f.readlines()]
A = f.readlines()
for i in range(len(A)):
    A[i] = A[i].split()
    for j in range(3):
        A[i][j] = int(A[i][j])
f.close()

n = 0
for t in A:
    t.sort()
    if t[2] - t[1] == t[1] - t[0] and t[2] - t[1] != 0:
        n += 1

print(n)