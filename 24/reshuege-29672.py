# reshuege-29672
with open("24_29672.txt") as f:
    A = f.readlines()

counter = 0
for s in A:
    counterE = 0
    counterA = 0
    for l in s:
        if l == "E":
            counterE += 1
        if l == "A":
            counterA += 1
    if counterE > counterA:
        counter += 1

print(counter)