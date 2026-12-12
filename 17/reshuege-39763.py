# reshuege-39763
f = open("17_39763.txt")
A = f.readlines()
for i in range(len(A)):
    A[i] = int(A[i]) 
f.close()

counter = 0
max_sum = 0
for i in range(0, len(A) - 2):
    a, b, c = A[i], A[i + 1], A[i + 2]
    if a + b > c and b + c > a and c + a > b:
        B = [a, b, c]
        B.sort()
        a, b, c = B
        if c**2 < a**2 + b**2:
            counter += 1
            s = a + b + c
            if s > max_sum:
                max_sum = s

print(counter, max_sum)