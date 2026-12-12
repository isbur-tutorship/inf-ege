# kompege-variant-25011999
f = open("26_variant-25011999.txt")
N = f.readline()
A = [[int(x) for x in _.split()] for _ in f.readlines()]
f.close()

A.sort()

#print(A)

max_counter = 0
max_row = -1
counter = 0
previous_row = A[0][0]
for i in range(1, len(A)):
    
    if previous_row != A[i][0]:
        counter = 0
    else:
        if A[i][1] == A[i-1][1] + 1:
            counter += 1
        elif A[i][1] == A[i-1][1]:
            pass
        else:
            counter = 0

    if counter > max_counter:
        max_counter = counter
        max_row = A[i][0]
    
    previous_row = A[i][0]

    #print(A[i], counter)
    
print(max_counter+1, max_row)