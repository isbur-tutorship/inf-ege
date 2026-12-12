# reshuege-27858
counter_max = 0
x_max = 0
for x in range(120115, 120201):
# for x in range(1, 7):
    counter = 0
    for i in range(1, x+1):
        if x % i == 0:
            counter += 1
    if counter >= counter_max:
        counter_max = counter
        x_max = x

print(counter_max, x_max)