# kompege-5675
from copy import copy

f = open("22_5675.csv")
file = f.readlines()
f.close()
file = [file[i][0:-2] for i in range(len(file))]
for i in range(len(file)):
    A = copy(file[i].split(";"))
    file[i] = {}
    file[i]["id"] = int(A[0])
    file[i]["duration"] = int(A[1])
    file[i]["dependencies"] = [int(_) for _ in A[2].split(',')]


#for ost in range(len(file)):
#  print(file[ost])


finish_times = []
for x in range(1, 9):
    print("#"*10)
    for i in range(len(file)):
        print(file[i])
        dependencies = file[i]["dependencies"]
        if file[i]["dependencies"] == [0]:
            file[i]["exit_time"] = file[i]["duration"]
        else:
            if dependencies == [-1]:
                dependencies = [x]
            exit_times = []
            for dependency in dependencies:
                exit_times.append(file[dependency - 1]["exit_time"])
            file[i]["exit_time"] = max(exit_times) + file[i]["duration"]
    finish_times.append(max([_["exit_time"] for _ in file]))

print(finish_times)






