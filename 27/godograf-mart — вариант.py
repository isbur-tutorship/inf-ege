def find(A):
    for i in range(len(A)):
        if A[i] % 17 == 0:
            if i == 0:
                return [A[0], A[1]]
            else:
                return [A[0], A[i]]
    return [0, 0]

f = open("27_B_godograf-mart.txt")
N = int(f.readline())
A = [int(x) for x in f.readlines()]
f.close()

B = [x for x in A if x % 2 == 0]
C = [x for x in A if x % 2 == 1]

B.sort(reverse = True)
C.sort(reverse = True)

a, b = find(B)
c, d = find(C)
if a + b > c + d:
    print(a, b)
else:
    print(c, d)

# 8759 3077
# 10000 9996