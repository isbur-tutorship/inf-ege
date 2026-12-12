# godograf-mai-22
def convert(a, k):
    s = ""
    while a > 0:
        s = str(a % k) + s
        a = a // k
    return s

def S(x):
    n = 3*16**2018-2*8**1028-3*4**1100-4**x-2022
    
    n4 = convert(n, 4)
    s = 0
    for d in n4:
        s += int(d)
    print(n4, s)
    return s

A = set()
for x in range(0, 4037):
    A.add(S(x))

print(len(A))
