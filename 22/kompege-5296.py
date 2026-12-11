# kompege-5296
def my_print(A):
    [print(x) for x in A]

f = open("22_5296.csv")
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


timeline = [0]*sum(x[1] for x in A)
for j, l in enumerate(A):
    if l[2] == [0]:
        l.append(l[1])
        for i in range(l[1]):
            timeline[i] += 1
    else:
        time0 = max([A[proc-1][3] for proc in l[2]])
        print(time0)
        l.append(
            time0 + l[1]
        )
        for i in range(l[1]):
            timeline[time0+i] += 1

    print(j, l)
    print(timeline)
#my_print(A)
#print(timeline)
print(max(timeline))
