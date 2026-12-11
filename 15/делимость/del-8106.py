# del-8106
#¬ДЕЛ(x, А) → (ДЕЛ(x, 6) → ¬ДЕЛ(x, 4))
for A in range(100, 1, -1):
    flag = False
    for x in range(1, 100):
        expr = x % A == 0 or not x % 6 == 0 or not x % 4 == 0
        if not expr:
            flag = True
            break
    if flag == False:
        print(A) 
        break