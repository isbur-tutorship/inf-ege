# reshuege-13745
# ((x ≤ 9) →(x ⋅ x ≤ A)) ⋀ ((y ⋅ y ≤ A) → (y ≤ 9))
for A in range(200):
    flag = False
    for y in range(200):
        for x in range(400):
            expr = ((x <= 9) <= (x**2 <= A)) and ((y**2 <= A) <= (y <= 9))
            if expr == False:
                flag = True
                break
        if flag == True:
            break
    if flag == False:
        print(A)