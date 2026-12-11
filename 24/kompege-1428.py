# kompege-1428
with open("24_1428.txt") as f:
    s = f.readline()
#a = s.replace("XY", " ").replace("XZ", " ")
b = s.replace("XY", "X Y").replace("XZ", "X Z")
#print(a)
#print(b)
print(max(len(x) for x in b.split()))