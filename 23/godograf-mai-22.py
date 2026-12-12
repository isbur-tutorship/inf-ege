# godograf-mai-22
from copy import deepcopy
global A

def f(x, s, B):
    if len(B) > 0:
        if x in B:
            return -2
    if x < -40 or x > 40:
        return -1
    if x == 30:
        A.add(s)
        return 1
    B1 = deepcopy(B)
    B1.add(x)
    f(x+2, s+"1", B1)
    B2 = deepcopy(B)
    B2.add(x)
    f(x-3, s+"2", B2)

A = set()
f(1, "", set())
print(len(A))