# kompege-2505 — вариант
f = open("24_2505.txt")
s = f.readline()
f.close()
#s = "CCBAABABCBC"

counter = {}
for i in range(len(s) - 2):
    if s[i] == s[i + 2]:
        if s[i+1] not in counter.keys():
            counter[s[i+1]] = 0
        counter[s[i+1]] += 1

max_l, max_n = "A", counter["A"]
for l in counter.keys():
    if counter[l] > max_n:
        max_l, max_n = l, counter[l]

print(counter)
print(max_l, max_n)
    