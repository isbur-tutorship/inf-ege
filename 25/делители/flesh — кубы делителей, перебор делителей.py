# flesh — кубы делителей, перебор делителей
for n in range(228225, 531136):
    dividers = []
    for i in range(2, int(n**0.5)):
        if n % i == 0:
            if i != n // i:
                dividers.extend([i, n // i])
            else:
                dividers.append(i)
    counter = 0
    cubes = []
    for divider in dividers:
        if divider ** (1/3) == int(divider ** (1/3)):
            counter += 1
            cubes.append(divider)
    if counter >= 3:
        print(n, counter, max(cubes))
