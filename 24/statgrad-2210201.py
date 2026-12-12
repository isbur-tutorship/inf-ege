f = open("24_statgrad-2210201.txt")
s = f.readline()
f.close()


prev_f_i = s.find("F")
max_len = 0
cou = 0
#print(prev_f_i)
for i, l in enumerate(s):
    #print(i, l)
    if i <= prev_f_i:
        #print("pass")
        continue
    if l == "F":
        #print("curr", i, "prev", prev_f_i)

        cur_len = i - prev_f_i + 1

        if cou > 2:
            prev_f_i = i
        
        if cou <= 2:
            max_len = max(cur_len, max_len)

        cou = 0
        
    if l == "A":
        cou += 1
    

print(max_len)