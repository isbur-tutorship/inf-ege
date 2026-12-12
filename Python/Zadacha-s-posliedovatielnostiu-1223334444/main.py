n = int(input())
counter = 0
j = 1
for i in range(1, n+1):
    
    if counter == j:
        counter = 0
        j += 1
    counter += 1

    print(j, end=" ")
    