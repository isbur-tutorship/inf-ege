# reshuege-38604
f = open("27_A_38604.txt")
N = int(f.readline())
A = [int(x) for x in f.readlines()]
f.close()

s = 0
for i in range(len(A)):
    s += A[i]