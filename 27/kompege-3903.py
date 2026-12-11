# kompege-3903
f = open("27_B_3903.txt")
N, K = [int(x) for x in f.readline().split()]
A = [int(x) for x in f.readlines()]
f.close()

s = 0
max_s = 0
for x in A:
    s += x
    if s < 0:
        s = 0
    if s > max_s:
        max_s = s

print(max_s // K + 1)