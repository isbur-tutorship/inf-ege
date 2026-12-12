# dosrok-22
def fif(N):
    s = ""
    for i in range(5):
        s = str(N%5) + s
        N = N // 5
    return s

for i in range(3121):
    s = fif(i)
    if s[0] != "4":
        continue
    flag = False
    for j in range(1, 4):
        #print(s[j], s[j+1])
        if s[j] == "0" and s[j+1] == "0":
            flag = True
            break
    if flag == False:
        print(s)
        break
        