# reshuege-33529
f = open("27_B_33529.txt")
N = f.readline()
A = f.readlines()
f.close()

for i in range(len(A)):
    A[i] = [int(x) for x in A[i].split()]

s = 0
count_even = 0
count_odd = 0
min_odd_diff = abs(A[0][0]-A[0][1])
for i in range(len(A)):
    m = max(A[i][0], A[i][1])
    diff = m - min(A[i][0], A[i][1])
    if diff % 2 == 1 and diff < min_odd_diff:
        min_odd_diff = diff
    s += m
    if m % 2 == 0:
        count_even += 1
    else:
        count_odd += 1

print(s, count_even, count_odd, min_odd_diff)
# 121184