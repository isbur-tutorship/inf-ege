# kompege-5988
f = open("26_5988.txt")
N = int(f.readline())
#file = f.readlines()
A = []
for i in range(N):
    A.append([int(_) for _ in f.readline().split()])
f.close
A.sort(reverse = True)
#print(A)
k = 1
j = 0
ans_len = A[j][0]
for i in range(1, len(A)):
    diff = A[j][0]-A[i][0]
    #print(i, j, diff)
    if (diff >= 7) and (A[i][1] != A[j][1]):
        k = k+1
        j = i
        ans_len = A[j][0]

# i, j = 0, 0
# while i < N:
#     while j < N:
#         if A[i][0]-A[j][0]>=7:
#             i = j
#             j = i + 1
#         j += 1

print(k, ans_len)
    