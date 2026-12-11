n = int(input())

A = input().split()
for i in range(len(A)):
    A[i] = int(A[i])

for x in A:
    cond1 = (len(hex(x)) - 2) >= 3
    cond2 = hex(x)[-1] == "4"
    cond3 = str(x).count("8") >= 1
    if cond1 and cond2 and cond3:
        print(777, end=" ")
    else:
        print(x, end = " ")