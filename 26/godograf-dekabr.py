f = open("26_godograf-dekabr_output.txt", "r")
M = 100000
A = f.readlines()
f.close()

for i in range(len(A)):
    cost, letter = A[i].split()
    cost = int(cost)
    A[i] = [cost, letter]

Letters = ["B", "C", "D", "E"]
for letter in Letters:
    s = 0
    i = 0
    counter_A = 0
    counter = 0
    while s <= M:

        if A[i][1] == letter:
            s += A[i][0]
            counter += 1
        
        if A[i][1] == "A":
            counter_A += 1
            counter += 1
        i += 1

    print(M-(s-A[i][0]), counter_A, i, counter)

    s = s - A[i][0]
    j = i-1
    while s <= M:
        while A[j][1] != letter:
            j -= 1
        #print(A[j])
        if A[i][1] == "A":
            s = s - A[j][0] + A[i][0]
            counter_A += 1
            j -= 1
        i += 1

    s = s + A[j][0] - A[i][0]
    counter_A -= 1

    print(s, i, counter_A)
    print("#"*40)