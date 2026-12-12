# reshuege-35482
f = open("24_35482.txt")
A = f.readlines() 
f.close() 

c_min = A[0].count("G")
i_min = 0
for i in range(len(A)):
    c = A[i].count("G")
    if c < c_min:
        c_min = c
        i_min = i

B = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
c_max = A[i_min].count(B[0])
l_max = "A"
for l in B:
    c = A[i_min].count(l)
    if c >= c_max:
        c_max = c
        l_max = l

print(l_max)