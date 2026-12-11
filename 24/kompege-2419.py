# kompege-2419
f = open("24_2419.txt")
s = f.readline()
s = s.replace("A", " ").replace("B", " ").split()
print(max(len(x) for x in s))