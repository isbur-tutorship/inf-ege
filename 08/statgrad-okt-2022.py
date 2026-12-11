# statgrad-okt-2022
def foo(n):
    counter = 0
    for d in n:
        if int(d) % 2 == 1:
            counter += 1
    return counter

A = [str(x) for x in range(0,9)]
A2 = [str(x) for x in range(1,9)]
counter = 0
for a in A2:
    for b in A:
        for c in A:
            for d in A:
                for e in A:
                    for f in A:
                        n = a+b+c+d+e+f
                        if n.count("4") == 1 and foo(n) == 2:
                            counter += 1
print(counter)