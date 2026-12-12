counter = 0

def choice(s):
    #print(s)
    n = len(s)
    if n >= 8:
        print(s)
        global counter
        counter += 1
        return
    if (s[n-1] == s[n-2]):
        s = s + str(int(not bool(int(s[n-1]))))
        choice(s)
    else:
        choice(s+"0")
        choice(s+'1')

choice("00")
choice("01")
choice("10")
choice("11")

print(counter)