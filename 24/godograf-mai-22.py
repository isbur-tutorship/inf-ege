f = open("24_godograf-mai-22.txt")
s = f.readline()
f.close()

#s = "AAAAACCCCBCAAAAACCCC"

s = s.replace("B", " ") + " "
t = ""
flagA = False
flagC = False
for i in range(len(s)):
    if s[i] == "A":
        if flagA == False:
            count = 1
            flagA = True
        else:
            count += 1
        if s[i + 1] != "A":
            t = t + str(count) + "."
            flagA = False
    elif s[i] == "C":
        if flagC == False:
            count = 1
            flagC = True
        else:
            count += 1
        if s[i+1] != "C":
            t = t + str(count) + "."
            flagC = False
    else:
        t += s[i]
    
 

#for subs in s.split():
#    numbers = subs.split(".")
#    for i in range(len(numbers)):
#        if numbers[i] % 2 == 1: