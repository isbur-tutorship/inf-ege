# таблица истинности — импликация
A = [0, 1]
for w in A:
    for x in A:
        for y in A:
            for z in A:
                # ((¬z ∨ w) ∧ (¬x ≡ y)) → (x ∧ z)
                expr = ((not z or w) and (not x == y)) <= (x and z)
                if expr == False:
                    print(w,x,y,z,int(expr))