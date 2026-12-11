# kompege-2720
f = open("27_B_2720.txt")
N = int(f.readline())
A = [int(x) for x in f.readlines()]
f.close()

counter = 0
for x in A:
    if x % 7 == 0:
        counter += 1

print(counter*(counter-1)/2 + counter*(N-counter))