# godograf-mart
# Сколько нулей в записи этого числа в системе счисления с основанием 6?
n = 36**7 + 6**19 - 18
#n = 127
print(n)

k = 6
s = ""
while n > 0:
    digit = n % k
    s = str(digit) + s
    n = n // k

print(s)
print(s.count('0'))