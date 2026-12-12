# reshuege-38959 — while и не только
def M(N):
    counter = 0
    product = 1
    for i in range(2, int(N**0.5)+1):
    # for i in range(2, int(N/2)+1):
    # for i in range(2, N+1):
        if N % i == 0:
            counter += 1
            product *= i
        if counter >= 5:
            break
    if counter == 5:
        return product
    else:
        return 0

counter = 0
N = 200000001
while counter < 5:
    #print(N)
    result = M(N)
    #print(result)
    if result > 0 and result < N:
        print(N, result) 
        counter += 1
    N = N+1