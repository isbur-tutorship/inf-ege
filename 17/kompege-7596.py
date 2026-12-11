# kompege-7596
A = [int(x) for x in open("17_7596.txt").readlines()]

B = [x for x in A if len(str(x)) == 3 and x % 10 == 5]

val = min(B)

counter = 0
min_sum = 2 * 10**5 + 1
for i in range(len(A) - 1):
    if (len(str(A[i])) == 3 and len(str(A[i+1])) != 3) or (len(str(A[i])) != 3 and len(str(A[i+1])) == 3):
        if (A[i] + A[i+1]) % val == 0:
            counter += 1
            if min_sum > A[i]+A[i+1]:
                min_sum = A[i]+A[i+1]

print(counter, min_sum)