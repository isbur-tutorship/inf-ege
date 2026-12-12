# reshuege-29674 — Влад
f = open('26_29674.txt')
a = []
n = int(f.readline())
s = 0
max_sum = 0
for i in f:
    x = int(i)
    if x <= 100:
        s += x
    else:
        a.append(x)
a.sort()
for i in range(len(a)):
    if i < len(a)//2:
        s += a[i]*0.7
        max_sum = a[i]
    else:
        s += a[i]
print(s, max_sum)
