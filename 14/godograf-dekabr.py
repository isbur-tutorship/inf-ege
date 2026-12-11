# godograf-dekabr
n = 12*7135+11*792-63*722+17*711+157
print(n)
#n = 63
s = ""
while n > 0:
    digit = n % 7
    s = str(digit) + s
    n = n // 7

print(s)