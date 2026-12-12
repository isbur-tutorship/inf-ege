# reshuege-33528
f = open("26_33528.txt")
N, M = [int(x) for x in f.readline().split()]
A = []
B = []
for s in f.readlines():
    s = s.split()
    if s[2] == "A":
        A.append([int(s[0]), int(s[1])])
    else:
        B.append([int(s[0]), int(s[1])])
f.close()



A.sort(key=lambda x:x[0])
B.sort(key=lambda x:x[0])

s = 0
maxi = 0
for i in range(len(A)):
    for j in range(A[i][1]):
        if s + A[i][0] < M:
            s += A[i][0]
            maxi = i

print(M - s, A[maxi])

count = 0
for i in range(len(B)):
    for j in range(B[i][1]):
        if s + B[i][0] < M:
            s += B[i][0]
            count += 1
            maxi = i

print(M-s, B[maxi], count)