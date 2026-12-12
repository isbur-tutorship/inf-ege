# godograf-dekabr — вариант
def F(n):
    if n == 0:
        return 0
    if n % 2 == 0:
        return F(n//2) + 3
    if n % 2 == 1:
        return 2*F(n-1) + 1

A = set()
for i in range (1, 1001):
    A.add(F(i))

print(len(A))