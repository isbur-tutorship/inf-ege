# reshuege-37336
with open("17_37336.txt") as file:
    A = file.readlines()
A = [int(x) for x in A]
количество = 0
макс_сумма = 0
for i in range(0, len(A) - 1):
    if A[i] % 3 == 0 or A[i+1] % 3 == 0:
        количество += 1
        сумма = A[i] + A[i+1]
        if сумма > макс_сумма:
            макс_сумма = сумма

print(количество, макс_сумма)