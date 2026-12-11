# dosrok-22 — вариант
N = 3*16**2018-2*8**1028-2**1050-2022
#N = 128
k = 4
s = ""
while N > 0:
    s = str(N%k) + s
    N = N // k
print(s)
print(s.count("3"))