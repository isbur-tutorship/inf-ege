# godograf-mai-22
a = "101101"
i = 1
b = ""
while i <= len(a):
    c = a[i-1]
    if c == "1":
        b = b + "0"
    if c == "0":
        b = b + "1"
    i = i + 1
print(b)