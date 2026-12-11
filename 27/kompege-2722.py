# kompege-2722
f = open('27_B_2722.txt')
N = int(f.readline())
A = [int(x) for x in f.readlines()]
f.close()

c5o = c5e = co = ce =  0
for x in A:
    if x % 2 == 0:
        if x % 5 == 0:
            c5e += 1
        else:
            ce += 1
    else:
        if x % 5 == 0:
            c5o += 1
        else:
            co += 1


print( \
    c5o*c5e + c5o*ce + c5e*co \
)