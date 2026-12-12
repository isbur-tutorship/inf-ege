# godograf-mai-22
def f(s):
    s = (s + 21) // 43
    P = 12
    Q = 8
    K1 = 0
    K2 = 0
    while s <= 100:
      s = s + P
      K1 = K1 + 1
    while s >= Q:
      s = s - Q
      K2 = K2 + 1
    K1 += s
    K2 += s
    return [K1, K2]

k = 0
for s in range(-10000, 10000):
    a = f(s)
    if a == [13, 17]:
        k+=1

print(k)
