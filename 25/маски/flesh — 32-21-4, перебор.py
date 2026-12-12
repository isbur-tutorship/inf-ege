# flesh — маска 32*21?4, делится на 2049, перебор
from itertools import product

# fnmatch("foo*bar", s)
# знак вопроса: ?
for a in range(10):
    # звёздочка длиной до 3
    for n in range(4):
        for x in product("0123456789", repeat = n):    
            s = ""
            for i in range(n):
                s += x[i]
            num = "32"+s+"21"+str(a)+"4"
            if int(num)%2049 == 0:
                print(num, int(num)//2049)

        
        
