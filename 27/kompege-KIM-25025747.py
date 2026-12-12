# kompege-KIM-25025747
f = open('27_0_KIM-25025747.txt')
N, D, T = [int(x) for x in f.readline().split()]
numbers = [int(x) for x in f.readlines()]
f.close()

counter = 0
ranges = []
for i in range(N):
    if numbers[i] % D == 0:
        ranges.append(counter)
        counter = 0
    else:
        counter += 1
ranges.append(counter)

answer = 0
for x in range(len(ranges) - T):
    answer += ranges[x] * ranges[x + T]

print(answer)


# 9190
# 592813517