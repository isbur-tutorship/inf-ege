f=open("17_stepik-10111.txt")
k=0 
x_max =-10000 
A=[int(x) for x in f.readlines() if x!="\n"]
for i in range(len(A)):
    if A[i-1] > A[i] and A[i+1] > A[i]:
        k += 1
        if A[i] > x_max:
            x_max = A[i]

print(k, x_max)