# godograf-mai-22
from functools import lru_cache


@lru_cache(None)
def f(a, b, c, p=False):
    if a + b + c >= 73:
        return 0
    ms = [(a + 3, b, c), (a, b + 3, c), (a, b, c + 3), (a + 13, b, c),
          (a, b + 13, c), (a, b, c + 13), (a + 23, b, c), (a, b + 23, c),
          (a, b, c + 23)]
    if any(f(*turn) == 0 for turn in ms):
        if p:
            print(1)
        return 1

# для 19ой задачи
#    if any(f(*turn) == 1 for turn in ms):
#        return 2

    if all(f(*turn) == 1 for turn in ms):
        return 2
    if any(f(*turn) == 2 for turn in ms):
        if p:
            print(3)
        return 3
    if all(f(*turn, p=True) in (1, 3) for turn in ms):
        return 4


# для 19ой задачи
#for s in range (1, 24):
#    if f (2, s, 2*s) == 2:
#        print(s)
#        break

for s in range(1, 24):
    if f(2, s, 2 * s) == 3:
        print("3", s)
    if f(2, s, 2 * s) == 4:
        print("4", s)

#f(2, 7, 14)
