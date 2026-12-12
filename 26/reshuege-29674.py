# reshuege-29674
f = open("26_29674.txt")
N = int(f.readline())
A = []
for s in f.readlines():
    A.append(int(s))
f.close()

print(A[:10])

B = []
for x in A:
    if x > 50:
        B.append(x)

B.sort()
print(B[:10])

discount = 0
for i in range(len(B) // 2):
    discount += B[i] * 0.25

total_sum = sum(A) - discount

if int(total_sum) == total_sum:
    pass
else:
    total_sum = int(total_sum) + 1

print(total_sum, B[len(B) // 2 - 1])