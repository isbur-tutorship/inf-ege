# kompege-3566
n = 3
n = bin(n)
n = n[2:]
if n[len(n)-1] == "0":
    n = "10" + n
else:
    n = "1" + n + "01"
print(n)
n = int(n, 2)
print(n)