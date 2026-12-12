# reshuege-37131
with open("24_37131.txt") as f:
    s = f.readline()

#s = "ABCAABAKLD"

l_max = 0
counter = 0
for i in range(len(s)):
    counter += 1
    if (s[i] == "K" and s[i+1] == "L") or (s[i] == "L" and s[i+1] == "K"):
        if counter > l_max:
            l_max = counter
        counter = 0
if counter > l_max:
    l_max = counter

print(l_max)