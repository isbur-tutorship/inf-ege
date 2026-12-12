# отрезки — Anton
def d(x): return 17 <= x <= 58
def c(x): return 29 <= x <= 80
def a(x, a1, a2): return a1 <= x <= a2
def f(x, a1, a2): return d(x) <= (((not c(x)) and (not a(x, a1, a2)))<= (not d(x)))

k = 10**10
for a1 in range(16, 81):
    for a2 in range(a1+1, 81):
        if all(f(x, a1, a2) == 1 for x in range(1, 101)):
            if a2-a1 < k: k = a2-a1

print(k)