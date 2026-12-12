# reshuege-27857
counter_max = 0
x_max = 0
for x in range(84052, 84131):
#for x in range(2, 49):
    counter = 0
    for i in range(1, x+1):
        if x % i == 0:
            counter += 1
    if counter > counter_max:
        counter_max = counter
        x_max = x
    
print(counter_max, x_max)