n = int(input())
for i in range(n):
    a, b, x, y = [int(n) for n in input().split()]
    answer = max(x*b, (a-1-x)*b, y*a, ((b-1-y)*a))
    print(answer)