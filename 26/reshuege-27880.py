# reshuege-27880
# Номер 27880

with open("26_27880.txt") as f:
    A = f.readlines()

# Грубо вырезано из исходного файла
S = 8358 
N = 2324
A = [int(x) for x in A]

A.sort()
total_size = 0
i = 0
while total_size < S:
    total_size += A[i]
    i += 1

total_size -= A[i-1]

print(i, A[i], S, total_size, S - total_size)

with open("output.txt", mode="w") as f:
    f.writelines([str(x) + "\n" for x in A])