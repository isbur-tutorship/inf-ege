# kompege-2003
A = [int(x) for x in open("17_2003.txt").readlines()]
max_item, counter = 0, 0
for i in range(len(A)):
    dividers = [7, 17, 19, 27]
    if (A[i] % 3 == 0) and all(A[i] % divider != 0 for divider in dividers):
        counter += 1
        max_item = max(A[i], max_item)

print(counter, max_item)