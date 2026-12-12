A = [int(x) for x in input().split()]

flag = 0
for i in range(20):
    if A[i] < 0:
        flag += 1
        continue
    if flag == 1:
        A[i] = 0
    if flag > 1:
        break

print(*A)