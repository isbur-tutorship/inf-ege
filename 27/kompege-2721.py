# kompege-2721
f = open('27_B_2721.txt')
N = int(f.readline())
A = [int(x) for x in f.readlines()]
f.close()

c65 = c13 = c5 = 0
for x in A:
    if x % 65 == 0:
        c65 += 1
    elif x % 13 == 0:
        c13 += 1
    elif x % 5 == 0:
        c5 += 1

print( \
    c65*(c65-1)/2 + \
    c65*(N-c65) + \
    c13 * c5 \
)