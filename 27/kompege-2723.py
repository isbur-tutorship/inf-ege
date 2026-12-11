# kompege-2723
f = open('27_A_2723.txt')
N = int(f.readline())
A = [int(x) for x in f.readlines()]
f.close()

c19 =  0
for x in A:
    if x % 19 == 0:
        c19 += 1


print( \
    c19*(c19-1)*(c19-2)/6 \
)