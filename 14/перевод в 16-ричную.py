# перевод в 16-ричную
n = 3*4**38+2*4**23+4**20+3*4**5+2*4**4+1
base = 16
s = ""
while n != 0:
    s = str(n % base) + s
    n = n // base
print(s)
print(s.count("0"))