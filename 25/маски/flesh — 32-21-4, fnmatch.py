# flesh — маска 32*21?4, делится на 2049, fnmatch
from fnmatch import fnmatch

# fnmatch(s, "foo*bar")
for n in range(0, 10**9, 2049):
    if fnmatch(str(n), "32*21?4"):
        print(n, n // 2049)
