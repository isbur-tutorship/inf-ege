# поразрядная конъюнкция — второй пример
def impl(a, b):
    return bool(not a or b)

#A = [0, 1]
#for a in A:
#    for b in A:
#        print(a, b, impl(a, b))

# x&51 = 0 ∨ (x&41 = 0 → x&А = 0)
def f(x,A):
    return (x & 51 == 0) or impl(
        x & 41 == 0,
        x & A == 0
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