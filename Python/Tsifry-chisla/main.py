n = int(input())    # n — четырёхзначное

length = len(str(n))
for i in range(length):
    a = n // 10 ** (length - 1 - i) % 10
    print(a)
