# kompege-devinf-20230502
f = open("27_B_devinf-20230502.txt")
k = int(f.readline())
N = int(f.readline())
A = [int(x) for x in f.readlines()]
f.close()

B_even = [0]*N
B_odd = [0]*N
B_26 = [0]*N
cur_max_even = 0
cur_max_odd = 0
cur_max_26 = 0
for i in range(N):
    if A[i] % 2 == 0:
        if A[i] > cur_max_even:
            cur_max_even = A[i]
    else:
        if A[i] > cur_max_odd:
            cur_max_odd = A[i]
    if A[i] % 26 == 0:
        if A[i] > cur_max_26:
            cur_max_26 = A[i]
    B_even[i] = cur_max_even
    B_odd[i] = cur_max_odd
    B_26[i] = cur_max_26

C_even = [0]*N
C_odd = [0]*N
C_26 = [0]*N
cur_max_even = 0
cur_max_odd = 0
cur_max_26 = 0
for i in range(N-1, -1, -1):
    if A[i] % 2 == 0:
        if A[i] > cur_max_even:
            cur_max_even = A[i]
    else:
        if A[i] > cur_max_odd:
            cur_max_odd = A[i]
    if A[i] % 26 == 0:
        if A[i] > cur_max_26:
            cur_max_26 = A[i]
    C_even[i] = cur_max_even
    C_odd[i] = cur_max_odd
    C_26[i] = cur_max_26

#print(A[:10])
#print(B_even[:10])
#print(C_even[:10])
#print(B_odd[:10])
#print(C_odd[:10])
    
max_sum = 0
for i in range(N-k):
    a = B_odd[i-k]
    b = C_26[i+k]
    c = B_26[i-k]
    d = C_odd[i+k]
    #print(a,b,c,d)
    #if (a - b) % 2 == 1 and ((a % 26 == 0) or (b % 26 == 0)):
    #    if a + b > max_sum:
    #        max_sum = a + b
    #if (c - d) % 2 == 1 and ((c % 26 == 0) or (d % 26 == 0)):
    #    if c + d > max_sum:
    #        max_sum = c + d
    max_sum = max(max_sum, a + b, c + d)
print(max_sum)

#7142269