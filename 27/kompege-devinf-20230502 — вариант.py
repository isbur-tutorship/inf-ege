# kompege-devinf-20230502 — вариант
f = open("27_0_devinf-20230502.txt")
k = int(f.readline())
N = int(f.readline())
A = [int(x) for x in f.readlines()]
f.close()

B_even = [0]*N
B_odd = [0]*N
cur_max_even = 0
cur_max_odd = 0
for i in range(N):
    if A[i] % 2 == 0:
        if A[i] > cur_max_even:
            cur_max_even = A[i]
    else:
        if A[i] > cur_max_odd:
            cur_max_odd = A[i]
    B_even[i] = cur_max_even
    B_odd[i] = cur_max_odd

C_even = [0]*N
C_odd = [0]*N
cur_max_even = 0
cur_max_odd = 0
for i in range(N-1, -1, -1):
    if A[i] % 2 == 0:
        if A[i] > cur_max_even:
            cur_max_even = A[i]
    else:
        if A[i] > cur_max_odd:
            cur_max_odd = A[i]
    C_even[i] = cur_max_even
    C_odd[i] = cur_max_odd

print(A[:10])
print(B_even[:10])
print(C_even[:10])
print(B_odd[:10])
print(C_odd[:10])
    
max_sum = 0
for i in range(k, N-k):
    a = A[i]
    if a % 2 == 0:
        b = B_odd[i-k]
        c = C_odd[i+k]
    else:
        b = B_even[i-k]
        c = C_even[i+k]
    print(a,b,c)
    if (a - b) % 2 == 1 and ((a % 26 == 0) or (b % 26 == 0)):
        if a + b > max_sum:
            max_sum = a + b
    if (a - c) % 2 == 1 and ((a % 26 == 0) or (c % 26 == 0)):
        if a + c > max_sum:
            max_sum = a + c

print(max_sum)
