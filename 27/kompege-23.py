# kompege-23
f = open("27_B_23.txt")
N = f.readline()
A = [[int(_) for _ in x.split()] for x in f.readlines()]
diffs = [[abs(x[1] - x[0]), i] for i, x in enumerate(A)]
diffs.sort()
min_diff = min([x[0] for x in diffs if x[0] % 3 != 0][:10])
max_sum = sum([max(x) for x in A])
print(max_sum-min_diff)