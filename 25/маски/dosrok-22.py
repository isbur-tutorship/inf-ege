# dosrok-22

for a in range(10):
    for b in range(10):
        s="12345"+str(a)+"6"+str(b)+"8"  
        q=int(s) % 17
        r = int(s) // 17
        if q == 0:
            print(a,b,s,q, r)



     
 