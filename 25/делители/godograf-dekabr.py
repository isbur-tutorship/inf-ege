# godograf-dekabr
Answers = []
N = 500000001
while len(Answers) <= 5:

    counter = 0
    product = 1
    for i in range(2, int(N ** 0.5) + 1):
        if N % i == 0:
            counter += 1
            product *= i
            if counter == 5:
                if product % 100 == 91 and product <= N:
                    Answers.append([product, i])
                    print(product, i)
                break
    N += 1
print(Answers)