# reshuege-28681
def f(n):
    s = bin(n)[2:]
    s = s.replace("1", "2").replace("0", "1").replace("2", "0")
    s = int(s, 2)
    return n-s


print(f(128))
for i in range(128, 256):
    if f(i) == 105:
        print(i)
        break