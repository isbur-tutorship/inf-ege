# kompege-3902
def getNode(s):
    #mask = "255 255 224 0"
    n = 224
    s = s.split()
    s = [int(x)for x in s]
    s[2] = s[2] & n
    s[3] = 0
    return " ".join(str(x) for x in s)

f = open("26_3902.txt")
N = f.readline()
A = [getNode(x) for x in f.readlines()]
f.close()

B = set()
for x in A:
    B.add(x)
B = list(B)

for i in range(len(B)):
    n = A.count(B[i])
    B[i] = (n, B[i])

B.sort(reverse = True)

print(B[:100])