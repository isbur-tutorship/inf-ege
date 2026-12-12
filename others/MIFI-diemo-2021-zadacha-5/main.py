flag = True
n_max = int(input())
counter = 0
if n_max % 2 == 1:
    counter = 1
while flag:
    n = int(input())

    if n > n_max and n % 2 == 1:
        n_max = n
        counter = 1
    elif n == n_max:
        counter += 1

    if n == 0:
        flag = False

print(counter)