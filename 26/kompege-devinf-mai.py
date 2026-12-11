# kompege-devinf-mai
import time
start = time.time()

f = open('26_devinf-mai.txt')
k = int(f.readline())
n = int(f.readline())
A = [[int(y) for y in x.split()] for x in f.readlines()]
f.close()

A.sort()

print(A[:10])

B = [0]*1441
C = [0]*1441
rejected = 0
for claim in A:
    if B[claim[0]]+1 <= k:
        for min in range(claim[0], claim[0]+claim[1]+1):
            B[min] += 1
        for min in range(claim[0]+1, claim[0]+claim[1]):
            C[min] += 1
    else:
        rejected += 1

#print(B)

print(rejected, C.count(k))

end = time.time()
print(end - start)