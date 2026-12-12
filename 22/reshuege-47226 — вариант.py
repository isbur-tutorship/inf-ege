# reshuege-47226 — вариант
def my_print(A):
    [print(x) for x in A]

f = open("22_47226.csv")
A  = f.readlines()
A = [s[:-2] for s in A]
A = [s.split(";") for s in A]
for i in range(len(A)):
    A[i][0] = int(A[i][0])
    A[i][1] = int(A[i][1])
    if "," in A[i][2]:
        A[i][2] = [int(x) for x in A[i][2].split(",")]
    else:
        A[i][2] = [int(A[i][2])]


for i in range(len(A)):
    if A[i][2] == [0]:
        A[i].append(A[i][1])
    else:
        A[i].append(
            max([A[proc-1][3] for proc in A[i][2]]) + A[i][1]
        )
print(max(x[3] for x in A))