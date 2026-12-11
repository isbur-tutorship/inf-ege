# reshuege-34509
for A in range(0, 100):
    flag = False
    for x in range(0,100):
        выражение = ((x & 28 != 0) or (x & 45 != 0)) <= ((x & 17 == 0) <= (x & A != 0))
        if выражение == False:
            flag = True
            break
    if flag == False:
        print(A)