# flesh — кубы делителей
for n in range(228225, 531136):
    k = 0
    cubes = []
    for i in range(3, int(n**(1/3)), 2):
        if (n % (i**3)) == 0:
            k += 1
            cubes.append(i)
    if k >= 4:
        print(n, k, max(cubes)**3)
