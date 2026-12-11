# stepik-2
s = "7" * 61

while s.find("111") != -1 or s.find("777") != -1:
    if s.find("111") != -1:
        s = s.replace("111", "7", 1)
    else:
        s = s.replace("777", "1", 1)

print(s)