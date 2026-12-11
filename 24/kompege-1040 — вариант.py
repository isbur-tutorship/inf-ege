# kompege-1040 — вариант
s = open("24_1040.txt").readline()
d = ""
for i in range(len(s)):
    if s[i] not in "0123456789":
        d += " "
    else:
        d += s[i]
print(max(len(x) for x in d.split()))
    