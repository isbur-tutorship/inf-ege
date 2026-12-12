f = open("27_B_godograf-mart.txt")
N = int(f.readline())
A = [int(x) for x in f.readlines()]
f.close()

max_even_17 = 0
i_max_even_17 = 0
max_odd_17 = 0
i_max_odd_17 = 0
max_even = 0 
i_max_even = -1
second_max_even = 0
i_second_max_even = -1
max_odd = 0
i_max_odd = -1
second_max_odd = 0
i_second_max_odd = -1

for i in range(N):
    if A[i] % 2 == 0:
        if max_even <= A[i]:
            second_max_even = max_even
            i_second_max_even = i_max_even
            max_even = A[i]
            i_max_even = i
        if A[i] % 17 == 0:
            if max_even_17 < A[i]:
                max_even_17 = A[i]
                i_max_even_17 = i
    else:
        if max_odd <= A[i]:
            second_max_odd = max_odd
            i_second_max_odd = i_max_odd
            max_odd = A[i]
            i_max_odd = i
        if A[i] % 17 == 0:
            if max_odd_17 < A[i]:
                max_odd_17 = A[i]
                i_max_odd_17 = i

if i_max_odd == i_max_odd_17:
    a = max_odd_17
    b = second_max_odd
else:
    a = max_odd
    b = max_odd_17

if i_max_even == i_max_even_17:
    c = max_even_17
    d = second_max_even
else:
    c = max_even
    d = max_even_17
    
if a + b > c + d:
    print(a, b)
else:
    print(c, d)

# 8759 3077
# 10000 9996