# reshuege-27855
for n in range(95632,95701):
#for n in range(2,48):
    s = []
    for i in range(2, n + 1):
        if n % i == 0 and i % 2 == 0:
            s.append(i)
    if len(s) == 6:
        print(s)
