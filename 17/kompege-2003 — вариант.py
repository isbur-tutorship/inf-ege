# kompege-2003 — вариант
A = [int(x) for x in open("17_2003.txt").readlines()]
max_item, counter = 0, 0
for i in range(len(A)):
    if (A[i] % 3 == 0) and (A[i] % 7 != 0) and (A[i] % 17 != 0) and (A[i] % 19 != 0) and (A[i] % 27 != 0):
        counter += 1
        max_item = max(A[i], max_item)

print(counter, max_item)