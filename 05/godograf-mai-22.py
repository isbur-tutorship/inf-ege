# godograf-mai-22
def f(n):
    n = bin(n)[2:]
    if n[len(n)-1] == "0":
        n = "1"+n+"10"
    else:
        n = "11"+n+"0"
    n = int(n, 2)
    return n

A = set()
for x in range(1, 300):
    if 800 <= f(x) <= 1500:
        A.add(f(x))

print(len(A))