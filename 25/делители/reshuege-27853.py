# reshuege-27853
for x in range(312614,312652):
#for x in range(1,13):
    A = []
    for i in range(1, x+1):
        if x % i == 0:
            A.append(i)
    #print(*A)
    if len(A) == 6:
        print(*A)
