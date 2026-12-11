# kompege-5446
# Видимо, неправильно
#f = open("26_5446_OV.txt")
f = open("26_5446.txt")
N = int(f.readline())
file = f.readlines()
A = []
for i in range(len(file)):
    A.append([int(_) for _ in file[i].split()])
f.close
A.sort(reverse = True)
#print(A)
k = 1
j = 0
ans_len = A[j][0]
for i in range(1, len(A)):
    
    #print(i, j, diff)
    #Для вложенных труб (5446):
    if A[i][0] < A[j][0] - 2*A[j][1] - 3:
        k = k + 1
        ans_len = A[j][0]

    # Для вложенных коробок:
    #diff = A[j][0]-A[i][0]
    #if (diff >= 7) and (A[i][1] != A[j][1]):
    #    k = k+1
    #    j = i
    #    ans_len = A[j][0]

# i, j = 0, 0
# while i < N:
#     while j < N:
#         if A[i][0]-A[j][0]>=7:
#             i = j
#             j = i + 1
#         j += 1

print(k, ans_len)
    