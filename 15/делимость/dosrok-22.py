# dosrok-22
for A in range(1, 80):
    print()
    flag = False
    for x in range(1, 80):
        expr = ((x % 3 == 0) <= (not(x % 5 == 0))) or (x + A >= 70)
        if expr == False:
            flag = True
    if flag == False:
        print(A)