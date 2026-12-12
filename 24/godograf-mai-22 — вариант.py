# Неправильно! см. пример ниже

#f = open("24_godograf-mai-22.txt")
#s = f.readline()
#f.close()

s = "A"*5+"C"*5

s = s.replace("AA", "1").replace("CC", "1")
print(s)
s = s.replace("A", " ").replace("B", " ").replace("C", " ")

s = s.split()
print(max(len(x) for x in s))