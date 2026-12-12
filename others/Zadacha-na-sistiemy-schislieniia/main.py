def F(x, y, z):
    return x**2+3*y**3+y**2+y+3 == z**2+z+7

for x in range(2, 17):
    for y in range(4, 17):
        for z in range(8, 17):
            result = F(x, y, z)
            if result:
                print(x, y, z)