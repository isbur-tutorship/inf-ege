# reshuege-39253
s = open("24_39253.txt").readline()
A = s.split("D")
max_length = 0
for i in range(len(A)-1):
    current_length = len(A[i])+len(A[i+1]) + 1
    max_length = max(current_length, max_length)
print(max_length)