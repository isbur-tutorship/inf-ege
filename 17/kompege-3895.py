# kompege-3895
f = open("17_3895.txt")
A = [int(x) for x in f.readlines()]
f.close()

mean = sum(A)/len(A)
#print(A[:100])
#print(mean)
c=0
max_sum = -20001
for i in range(1, len(A)-2):
    if A[i]*A[i+1] > A[i-1]*A[i+2]:
        cur_sum = A[i]+A[i+1]
        if cur_sum > max_sum:
            max_sum = cur_sum
        if A[i] > mean or A[i+1] > mean:
            c += 1

print(max_sum, c)