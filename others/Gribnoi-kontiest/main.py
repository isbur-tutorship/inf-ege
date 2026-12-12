n = int(input())
A = []
for i in range(n):
    A.append(int(input()))

counter_max = 0
counter = 0
for i in range(n-1):
    if A[i+1] > A[i] and A[i] != 0:
        counter += 1
    else:
        if counter > counter_max:
            counter_max = counter
        counter = 0

if counter > counter_max:
    counter_max = counter

print(counter_max + 1)