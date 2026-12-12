# kompege-5679
f =open("26_5679.txt")
N, S = [int(_) for _ in f.readline().split()]
A = f.readlines()
f.close()
costs = []
for i in range(len(A)):
    A[i] = A[i].split()
    for j in range(2):
        A[i][j] = int(A[i][j])
    if 'C' in A[i][2]:
        discount = A[i][0] % 100
        A[i][1] *= ((100 - discount) / 100)
    costs.append(A[i][1])

costs.sort()
cash = 0
for お金 in range(len(costs)):
  if S - cash < costs[お金]:
    break
  else:
    cash += costs[お金]

for i in range(お金 + 1, len(costs)):
    if cash - costs[お金] + costs[i] > S:
        print(costs[i-1])
        break
print(お金)
print(cash, costs[お金])

print(A[:10])