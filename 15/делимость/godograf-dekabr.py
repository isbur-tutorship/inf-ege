# godograf-dekabr
for i in range(1, 150):
    A = i
    n = 1000
    answer = ""
    for x in range (1, n + 1):
        expr = (110 % A == 0) and (((x % 80 == 0) and (x % 75 == 0)) <= (x % A == 0))
        answer += str(int(expr))
    #print(answer, answer.count("1"))
    if answer.count("1") == n:
        print(i, answer)