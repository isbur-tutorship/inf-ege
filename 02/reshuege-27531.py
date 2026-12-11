# reshuege-27531
A = [0, 1]
for w in A:
    for x in A:
        for y in A:
            for z in A:
                F = (x <= y) and (y == (not z)) and (z or w)
                # print(w,x,y,z, int(F))
                if int(F) == 1:
                    print(w,x,y,z, int(F))