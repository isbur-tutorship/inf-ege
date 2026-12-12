#n, m = [int(x) for x in input().split()]
n, m = input().split()
n = int(n)
m = int(m)
n_abs = abs(n)
m_abs = abs(m)
if n_abs > m_abs:
    print(5*n, m)
else:
    print(n, m)

# n, m = input().split()

# for x in input.split():
#     x = int(x)
