# reshuege-33106
with open("27_B_33106.txt") as f:
    N = int(f.readline())
    A = [[int(x) for x in s.split()] for s in f.readlines()]

s = 0
B = []
for pair in A:
    B.append(max(pair)-min(pair))
    x = min(pair)
    s += x

print(s, s % 3)
B.sort()

#for i in range(len(B)):
#    print(B[i], B[i]%3)
for i in range(100):
    print(B[i], B[i]%3)

#n = s + 317
# 67407 — ответ

n = s + 7

print(n,n%3)
