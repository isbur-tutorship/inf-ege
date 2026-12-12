# reshuege-29672 — вариант
# Номер 29672

with open("24_29672.txt") as f:
    A = f.readlines()

counter = 0
for s in A:
    if s.count("E") > s.count("A"):
        counter += 1

print(counter)