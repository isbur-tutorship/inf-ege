# kompege-3890
s = []
for x1 in range(0, 204):
    a = x1*"1"+"2"+(203-x1)*"1"
    while "111" in a or "222" in a:
        if "111" in a:
            a = a.replace("111", "22", 1)
        else:
            a = a.replace("222", "11", 1)
    s.append(len(a))
print(max(s))