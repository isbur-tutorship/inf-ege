# reshuege-27802
from functools import lru_cache

@lru_cache(None)
def f(s):
    if s >= 68:
        return 0
    ms = [s+1, s+4, s*5]
    if any(f(x) == 0 for x in ms):
        return 1
    if all(f(x) == 1 for x in ms):
        return 2
    if any(f(x) == 2 for x in ms):
        return 3
    if all(f(x) in (1, 3) for x in ms):
        return 4

#for s in range(1, 68):
#    if f(s) == 2:
#        print(s)
#        break

for s in range(1, 68):
    if f(s) == 3:
        print(s)

for s in range(1, 68):
    if f(s) == 4:
        print(s)
