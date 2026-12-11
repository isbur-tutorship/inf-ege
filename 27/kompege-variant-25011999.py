# kompege-variant-25011999
f = open("27_B_variant-25011999.txt")
N, K = [int(x) for x in f.readline().split()]
A = [int(x) for x in f.readlines()]
f.close()


s = 0
j = 0
sample_length = 0
max_sample_length = 0
for i in range(len(A)):
    s += A[i]
    sample_length += 1
    while s > K:
        s -= A[j]
        sample_length -= 1
        j += 1
    max_sample_length = max(sample_length, max_sample_length)

print(max_sample_length)