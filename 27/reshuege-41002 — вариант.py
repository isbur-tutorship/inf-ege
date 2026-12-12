# reshuege-41002 — вариант
f = open('27_B_41002.txt', 'r')
f = f.readlines()
for i in range(len(f)):
    f[i] = int(f[i])
f = f[1::]
b = []
for j in range(0, len(f)):
    k = 0
    s = 0
    i = j
    while k != 30 and i != len(f):
        s += f[i]
        if f[i] > 0 and f[i] % 2 != 0:
            k += 1
        i += 1
    b.append(s)
print(max(b))
