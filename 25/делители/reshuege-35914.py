# reshuege-35914
for n in range(
    int(45 * 10**9**0.25), 
    int(50 * 10 **9 **0.25) + 1
):
    x = n
    while x % 2 == 0:
        x //= 2
    if x**0.25 == int(x**0.25):
        print(x)
    