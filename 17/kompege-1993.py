# kompege-1993
A = [int(x) for x in open("17_1993.txt").readlines()]
counter = 0
max_s = -20001
for i in range(len(A) - 1):
    s = A[i] + A[i+1]
    p = A[i] * A[i+1]
    if (s % 3 == 0) and (s % 6 != 0) and (str(p)[-1] == "8"):
        counter += 1
        max_s = max(s, max_s)

print(counter, max_s)