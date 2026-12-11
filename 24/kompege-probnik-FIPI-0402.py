# kompege-probnik-FIPI-0402
import re

f = open("24_probnik-FIPI-0402.txt")
s = f.readline()
f.close()

s = re.sub("[BC][BC]A", "1", s)
s = re.sub("[ABC]", " ", s)
print(max([len(x) for x in s.split()]))


