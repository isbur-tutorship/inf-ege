n = int(input())
for i in range(n):
    a, b, x, y = [int(x) for x in input().split()]
    answer = max((x-1)*b, (a-(x+1))*b, (y-1)*a, (b-(y+1)*a))
    print(answer)