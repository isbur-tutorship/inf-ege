# reshuege-47226
def my_print(A):
    [print(x) for x in A]

f = open("22_47226.csv")
A  = f.readlines()
A = [s[:-2] for s in A]
A = [s.split(";") for s in A]
for l in A:
    l[0] = int(l[0])
    l[1] = int(l[1])
    if "," in l[2]:
        l[2] = [int(x) for x in l[2].split(",")]
    else:
        l[2] = [int(l[2])]


for l in A:
    if l[2] == [0]:
        l.append(l[1])
    else:
        l.append(
            max([A[proc-1][3] for proc in l[2]]) + l[1]
        )
my_print(A)
print(max(x[3] for x in A))
