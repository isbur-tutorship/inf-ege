# reshuege-13737
A = ["Д", "Е", "К", "О", "Р"]

counter = 0
for l1 in A:
    for l2 in A:
        for l3 in A:
            for l4 in A:
                counter += 1
                print(counter, l1+l2+l3+l4)
