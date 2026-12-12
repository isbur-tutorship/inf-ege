# reshuege-37354
f = open("17_37354.txt")
A = f.readlines()
f.close()

A = [int(x) for x in A]

counter = 0
max_sum = 0
for i in range(len(A)):
    for j in range(i+1, len(A)):
        s = A[i] + A[j]
        p = A[i] * A[j]
        if s % 2 == 1 and p % 5 == 0:
            counter += 1
            if s > max_sum:
                max_sum = s

print(counter, max_sum)
