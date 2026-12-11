# kompege-4603
import fnmatch
for i in range(0, 10**8+1, 141):
    if fnmatch.fnmatch(str(i), "1234*7"):
        print(i, i // 141)
