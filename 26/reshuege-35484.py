# reshuege-35484
def find(mean, A):
    a = 0
    b = len(A) - 1
    while b - a > 1:
        middle = int((a + b) / 2)
        if mean > A[middle]:
            a = middle
        elif mean < A[middle]:
            b = middle
        elif mean == A[middle]:
            return middle
    return -1


f = open("26_35484.txt")
N = int(f.readline())
A = [int(x) for x in f.readlines()]
f.close()

A.sort()
B = [x for x in A if x % 2 == 0]

max_mean = 0
count = 0
for i in range(len(B)):
    for j in range(i+1, len(B)):
        mean = (B[i] + B[j]) / 2
        if find(mean, A) != -1:
            count += 1
            if mean > max_mean:
                max_mean = mean

print(count, max_mean)
        