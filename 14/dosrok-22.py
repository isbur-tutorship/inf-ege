# dosrok-22
N = 3*16**2018-2*8**1028-2**1050-2022
#N = 128
k = 4
c = 0
while N > 0:
    c+= N%k==3
    N = N // k
print(c)