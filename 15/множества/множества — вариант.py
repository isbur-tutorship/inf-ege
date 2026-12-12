# множества — вариант
def impl(A, B):
    return bool(not A or B)


#for A in [0, 1]:
#    for B in [0, 1]:
#        print(A, B, impl(A, B))
#0 0 True
#0 1 True
#1 0 False
#1 1 True

P = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21]
Q = [3, 6, 9, 12, 15, 18, 21, 24, 27, 30]
A = [3, 9, 15, 21]

X = [x for x in range(1, 100)]
for x in X:
    # ((x ∈ P) → (x ∈ A)) ∨ (¬(x ∈ A) → ¬(x ∈ Q))
    выражение = impl(
        (x in P),
        (x in A)
    ) or impl(
        not (x in A),
        not (x in Q)
    )
    выражение = int(выражение)
    print(выражение, end = "")
    #if выражение == 0:
    #    print(x, end = " ")

print(sum(A))