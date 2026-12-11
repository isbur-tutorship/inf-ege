# kompege-605
def F(n):
    global s
    s += n*n
    if n > 1:
        s += 2*n+1
        F(n-2)
        F(n//3)

s = 0
F(100)
print(s)