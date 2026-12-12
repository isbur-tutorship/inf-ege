counter = 0
for n in range(1, 10000):
    #if n % 2 == 1:
    #    counter += 1
    #else:
    #    if n**0.5 == int(n**0.5):
    #        counter += 1
    if int(n**(n-1)**0.5) == n**(n-1)**0.5:
        counter += 1
print(counter)