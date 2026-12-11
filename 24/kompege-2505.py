# kompege-2505
f = open("24_2505.txt")
s = f.readline()
f.close()
#s = "CCBAABABCBC"

counter = [0]*26
for i in range(len(s) - 2):
    if s[i] == s[i + 2]:
        counter[ord(s[i+1]) - ord("A")] += 1

max_l, max_n = counter.index(max(counter)), max(counter)

print(counter)
print(chr(max_l + ord("A")), max_n)
    