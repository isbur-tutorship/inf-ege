# dosrok
def F(N):
    s = bin(N)[2:]
    if N % 2 == 0:
        s = s+"10"
    else:
        s = "1"+s+"01"
    
    number = 0
    for i in range(len(s)):
        digit = int(s[len(s) - 1 - i])
        number += digit*2**i
    
    return(number)

for N in range(0, 100):
    result = F(N)
    if result > 516:
        print(N)