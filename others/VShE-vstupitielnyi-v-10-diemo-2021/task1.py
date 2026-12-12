n = int(input())

# n = abcd
a = n // 1000
b = n // 100 % 10
c = n // 10 % 10
d = n % 10

print(a, b, c, d)

if a + d == b + c:
    print("YES")
else:
    print("NO")
