# reshuege-27851
a = 210235
b = 210300
for i in range(a, b+1):
    x = 0
    d = []
    j = 2
    while j * j < i :
        if i % j == 0:
            x = x + 2
            d.extend([j, i // j])
        j += 1
    d.sort()
            
        
    if x == 4:
        print (*d)

