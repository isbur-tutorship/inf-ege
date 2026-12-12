# kompege-3890 — вариант
def f(s):
#    while s.find("111") != -1 or s.find("222") != -1:
    while "111" in s or "222" in s:
        #if s.find("111") != -1:
        if "111" in s:
            s = s.replace("111", "22", 1)
        else:
            s = s.replace("222", "11", 1)
    return s

A = []
for i in range(0, 204):
    s = "1" * i + "2" + "1"*(203-i)
    s = f(s)
    A.append(s)

print(max(len(x) for x in A))
[print(x) for x in A if len(x) == 7]