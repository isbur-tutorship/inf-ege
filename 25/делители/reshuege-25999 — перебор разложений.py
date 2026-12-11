# reshuege-25999 — перебор разложений
import math
upper_limit = int(math.log(400000000, 2))+1
for m in range(2, upper_limit, 2):
    for n in range(1, upper_limit, 2):
        N = 2**m*3**n 
        if 200000000 < N and N < 400000001:
            print(N)
