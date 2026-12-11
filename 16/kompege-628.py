# kompege-628
def F(n):
    if n <= 18:
        return n+3
    else:
        if n % 3 == 0:
            return (n // 3)*F(n // 3) + n - 12
        else:
            return F(n-1) + n*n + 5


counter = 0
for i in range(1, 1001):
    res = F(i)
    res = str(res)
    if all(int(d) % 2 == 0 for d in res):
        counter += 1


print(counter)