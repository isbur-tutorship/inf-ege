# kompege-17
def my_print(A):
    [print(x) for x in A]

f = open('18_17.csv')
N = 10
A = f.readlines()
A = [[int(x) for x in s.split(";")] for s in A]

B = [[0 for x in range(N)] for y in range(N)]
B[0][0] = A[0][0]
for i in range(1, N):
    B[0][i] = B[0][i-1] + A[0][i]
for i in range(1, N):
    B[i][0] = B[i-1][0] + A[i][0]
for i in range(1, N):
    for j in range(1, N):
        B[i][j] = min(B[i-1][j], B[i][j-1]) + A[i][j]

my_print(A)
print("#"*40)
my_print(B)
# 1204
# 502