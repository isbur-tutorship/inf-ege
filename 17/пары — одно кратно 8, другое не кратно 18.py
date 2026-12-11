def cond(a, b):
    return (a % 8 == 0) and (b % 18 != 0)


with open("17_пары.txt") as f:
    A = [int(x) for x in f.readlines()]

#f = open("17_пары.txt")
#A = [int(x) for x in f.readlines()]

#A = []
#for x in f.readlines():
#    A.append(int(x))

#A = []
#B = f.readlines()
#for i in range(0, len(B), 1):
#    A.append(int(B[i]))

counter = 0
smin = A[0]+A[1]
for i in range(len(A) - 1):
    a = A[i]
    b = A[i+1]
    if cond(a, b) or cond(b, a):
    #if ((a % 8 == 0) and (b % 18 != 0)) or ((b % 8 == 0) and (a % 18 != 0)):
        counter += 1
        s = a + b
        if s < smin:
            smin = s

print(counter, smin)
