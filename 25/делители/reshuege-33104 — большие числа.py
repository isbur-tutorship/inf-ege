# reshuege-33104 — большие числа
for n in range(289123456, 389123457):
# for n in range(289123456, 389123457):
#for n in range(5, 17):
    numDivs = 0
    if int(n**0.5) == n**0.5:
        numDivs = 1
        for i in range(2, int(n**0.5)):
            if n % i == 0:
                j = n // i
                numDivs += 2
            if numDivs > 3:
                break
    
    if numDivs == 3:
        print(n, j)
    #print(n, A)

# Ответ:
#294499921 2248091
#352275361 2571353
#373301041 2685619