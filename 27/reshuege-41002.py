# reshuege-41002
f = open("27_B_41002.txt")
A = f.readlines()
N = int(A[0])
A = A[1:]
A = [int(x) for x in A]
f.close() 

B = []
for i in range(len(A)):
    if A[i] > 0 and A[i] % 2 == 1:
        B.append(i) 

#print([A[i] for i in B])
#print(B)

s_max = 0
K = len(B) - len(B) % 30
for j in range(0, len(B)-K+1):
    s = 0
    i_1 = B[j]
    i_2 = B[j + K - 1]
    print("#")
    print(i_1, i_2)

    flag = False
    if i_1 != 0:
        if (A[i_1 - 1]) % 2 == 0:
            i_1 -= 1
            flag = True
        while A[i_1] % 2 == 0 and i_1 != 0:
            i_1 -= 1
        if A[i_1] % 2 == 1 and flag:
            i_1 += 1

    flag = False
    if i_2 != len(A) - 1:
        if (A[i_2 + 1]) % 2 == 0:
            i_2 += 1
            flag = True
        while A[i_2] % 2 == 0 and i_2 != (len(A) - 1):
            i_2 += 1
        if A[i_2] % 2 == 1 and flag:
            i_2 -= 1

    print(i_1, i_2)

    for i in range(i_1, i_2 + 1):
        #print(A[i], end=" ")
        s += A[i]
    if s > s_max:
        s_max = s
    print(s)

print("*", s_max)
