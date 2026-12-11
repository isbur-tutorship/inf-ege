# reshuege-36000 — двоичный поиск
def find(x, A):
    a = 0
    b = len(A) - 1
    while b - a > 1:
        middle = (a + b) // 2
        if x > A[middle]:
            a = middle
        elif x < A[middle]:
            b = middle
        elif x == A[middle]:
            return middle
    return -1

f = open("26_36000.txt")
N = f.readline()
A = [int(x) for x in f.readlines()]
f.close()

A.sort()

counter = 0
max_sum = 0
for i in range(len(A)):
    for j in range(i+1, len(A)):
        if A[i] % 2 != A[j] % 2:
            s = A[i] + A[j]

            if find(s, A) != -1:
                counter += 1
                if s > max_sum:
                    max_sum = s

print(counter, max_sum)

# 15 954387771