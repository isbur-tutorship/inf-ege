# kompege-535
for i in range(128):
    s = i
    n=1
    while s<94:
        s= s+8
        n = n*2
    if n == 128:
        print(i)
        break