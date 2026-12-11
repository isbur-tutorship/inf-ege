# kompege-2719
f = open("27_B_2719.txt")
N = f.readline()
A = [int(x) for x in f.readlines()]
f.close()

counter_even = counter_odd = 0
for x in A:
    if x % 2 == 0:
        counter_even += 1
    else:
        counter_odd += 1
print(counter_even*(counter_even - 1)/2 + counter_odd*(counter_odd - 1)/2)