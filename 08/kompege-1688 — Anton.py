# kompege-1688 — Anton
global A

def f(s, a, n):
    if n >= 1:
        for x in s:
            f(s, a+x, n-1)
    else:
        if all([a.count("Е") <= 2, a.count("И") <= 2, a.count("Я") <= 2]) and len(a.replace(".", "")) > 2:
            A.add(a)

#A = set()
#f("aa", "", 2)
#print(A)

A = set()
for l in ".КСН":
    for e in range(3):
        for i in range(3):
            for a in range(3):
                s = "Е"*e+"И"*i+"Я"*a
                f(s, l, len(s))

print(len(A))
print(A)
A = list(A)
A.sort()
#print("\n".join(A))
