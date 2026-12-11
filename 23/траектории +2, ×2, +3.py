# траектории +2, ×2, +3
counter = 0

def choice(n, s):
    s = s + " " + str(n)
    global counter
    #if n >= 11:
    #    if (n == 11):
    if n >= 22:
        if (n == 22):
            counter += 1
            print(s)
        return
    choice(n+2, s)
    choice(n*2, s)
    choice(n+3, s)

s = ""
#choice(2, s)
# 10 траекторий
choice(11, s)
# 10 траекторий

print(counter)