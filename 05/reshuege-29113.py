# reshuege-29113
def f(m):
    n = bin(m)[2:]
    n = n.replace("0", "2").replace("1", "0").replace("2", "1")
    n = int(n, 2)
    return(m-n)

for i in range(128, 256):
    a = f(i)
    if a == 185: print(i)