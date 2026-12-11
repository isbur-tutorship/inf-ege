# таблица истинности — y and (x != w)
A = [0, 1]
for w in A:
    for x in A:
        for y in A:
            for z in A:
                выражение = y and (x != w) and (not z  or x)
                if выражение == True:
                    print(w, x, z,
                        int(выражение)
                    )