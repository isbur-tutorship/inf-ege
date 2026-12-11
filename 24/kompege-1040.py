# kompege-1040
s = open("24_1040.txt").readline()
A = "QWERTYUIOPASDFGHJKLZXCVBNMqwertyuiopasdfghjklzxcvbnm"
for letter in A:
    s = s.replace(letter, " ")
#print(s[:100])
print(max(len(x) for x in s.split()))
    