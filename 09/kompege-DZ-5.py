# kompege-DZ-5
f = open('9_DZ-5.csv').readlines()
A = [[int(x) for x in s.split(';')] for s in f]
counter = 0
for triplet in A:
    a = min(triplet)
    b = max(triplet)
    c = sum(triplet) - a - b
    if c == (a + b) / 2:
        counter += 1

print(counter)
