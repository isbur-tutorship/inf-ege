# reshuege-33197 — 1
def div(x):
    d = []
    for i in range(int(x ** 0.5), 1, -1):
      if x % i == 0:
        a = i
        b = x//i
        if b - a <= 100:
          d.append(x - i)
          if len(d) >= 3:
            return True


ans = []
for mans in range(1000000, 2000000):
  if div(mans) == True:
    print(mans)