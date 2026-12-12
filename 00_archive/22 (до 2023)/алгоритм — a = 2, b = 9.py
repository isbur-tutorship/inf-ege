# алгоритм — a = 2, b = 9
for x in range(1000, 10000):
    s = x
    a=0
    b=1
    while x > 0:
        if x%2 > 0:
            a += 1
        else:
            b += x%5
        x = x//5
    #print(a, b)
    if a == 2 and b == 9:
        print(s)
        break
