# reshuege-35999 — Anton — вариант

for m in range(2,10000,2):
  for n in range(1,10000,2):
    N = 2**m * 3**n
    if N>=200000000 and N<=400000000:
      print(N)

    