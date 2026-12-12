# reshuege-34534
P = [x for x in range(2, 10+1)]
Q = [x for x in range(6, 14+1)]
A = [x for x in range(-3, -1)]
counter = 0
for x in range(-10,20):
    #  
    #выражение = not (x in A) or x in P or x in Q
    выражение = x in P or x in Q
    if выражение:
        counter += 1
        print(1, end="")
    else:
        print(0, end="")

print()
print(counter)