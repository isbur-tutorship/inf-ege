# reshuege-27850
j = 0
for x in range(245690, 245757):
#for x in range(5, 10):
    j += 1
    counter = 0
    A = []
    for i in range(2, x):
        if x % i == 0:
            counter += 1
            A.append(i)
    if counter == 0:
        print(j, x)