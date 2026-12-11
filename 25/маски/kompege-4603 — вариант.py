# kompege-4603 — вариант
aster = [""]
for l in range(10):
    aster.append(str(l))
    for a in range(10):
        aster.append(str(l) + str(a))
        for b in range(10):
            aster.append(str(l)+str(a) + str(b))
            
for a in aster:
    n = int("1234"+a+"7")
    if n % 141 == 0:
        print(n, n // 141)