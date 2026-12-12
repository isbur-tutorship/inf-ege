# поразрядная конъюнкция — второй пример — вариант
def impl(a, b):
    return bool(not a or b)

#A = [0, 1]
#for a in A:
#    for b in A:
#        print(a, b, impl(a, b))

#(X & 220 ≠ 0) → ((X & 110 = 0) → (X & A ≠ 0))
def f(X,A):
    return impl(
        (X & 220 != 0),
        impl(
            (X & 110 == 0), 
            (X & A != 0)
            )
    )


for A in range(1, 1000):
    flag = True
    for X in range(1, 1000):
        if f(X, A) == False:
            flag = False
            break
    if flag:
        print(A) 
        break