# reshuege-33197 — множество разностей
for n in range(1000000, 2000001):
#for n in range(16, 17):
    numDiffs = 0
    for i in range(1, int(n**0.5)+1):
        if n % i == 0:
            diff = abs(i-n//i)
            if diff <= 100:
                numDiffs += 1
            if numDiffs > 3:
                break
    if numDiffs == 3:
        print(n)

# Ответ:
#1113840
#1179360
#1208844
#1499400