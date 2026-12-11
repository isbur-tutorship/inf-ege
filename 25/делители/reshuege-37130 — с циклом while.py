# reshuege-37130 — с циклом while
counter = 0
n = 600001
while counter < 5:
    for i in range(8, n):
        if n % i == 0:
            if i % 10 == 7:
                print(n, i) 
                counter += 1
                break
    n += 1