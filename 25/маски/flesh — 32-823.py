# flesh — маска 32*823, делится на 123
from itertools import product

# fnmatch("foo*bar", s)
for n in range(4):
    for x in product("0123456789", repeat = n):    
        s = ""
        for i in range(n):
            s += x[i]
        num = "32"+s+"823"
        if int(num)%123 == 0:
            print(num)

        
        
