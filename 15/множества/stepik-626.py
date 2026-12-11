# stepik-626
# (x ∈ A) → ((x ∈ P) ∨ (x ∈ Q))
A = [x for x in range(-100, 100)]
P = [x for x in range(9, 20)]
Q = [x for x in range(24, 55)]

for x in range(-100,150):
    expr = 1 <= ((x in P) or (x in Q))
    print(int(expr), end = "")