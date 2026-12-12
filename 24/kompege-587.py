# kompege-587
k = 0
f = open('24_587.txt').readlines()
for i in range(len(f)):
  if f[i].count('B')/f[i].count('A')>1.05:
    k+=1
print(k)