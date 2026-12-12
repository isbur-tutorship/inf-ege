# flesh — маска 12345?7?8, делится на 29
k = 0
for zv in range(10):
    for vp in range(10):
        st = "12345"+str(vp)+"7"+str(zv)+"8"
        if (int(st)<10**9) and (int(st) % 29 == 0):
            k += 1
            print(int(st),int(st) // 29)
print(k)
        
        
