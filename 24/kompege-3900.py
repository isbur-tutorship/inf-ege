# kompege-3900
f = open("24_3900.txt")
s = f.readline()
f.close()

n = s.rfind("A")
for i in range(3):
    n = s.rfind("A", 0, n)

results = []
for i in range(n+1):
    if s[i] == "A":
        j = i
        asterisk = ""
        while s[j+1] != "A":
            j += 1
            asterisk += s[j]

        counter = 0
        for k in range(2):
            j += 1
            asterisk2 = ""
            while s[j+1] != "A":
                j += 1
                asterisk2 += s[j]
            if asterisk2 == asterisk:
                counter += 1

        if counter == 2:
            results.append(("A"+asterisk)*3+"A")

print(max(len(x) for x in results))