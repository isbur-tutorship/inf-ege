# kompege-3901
n = 700011
counter = 0
while counter < 5:
    s = str(n)
    if "1" not in s:
        if not(s[len(s)-1] == "2" and s[len(s) - 4] == "4"):
            if all( \
                not(s[i] == "0" and s[i+3] == "3") \
                for i in range(len(s) - 3) \
            ):
                counter += 1
                print(s, sum(int(x) for x in s))
    n += 13