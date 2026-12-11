# godograf-dekabr
def f(s):
    while s.find("555") != -1 or s.find("888") != -1:
        s = s.replace("555", "8", 1)
        s = s.replace("888", "55", 1)
    
    return(s)

for i in range(301, 450): 
    answer = f("8"*i) 
    if answer.count("8") < answer.count("5"):
        print(i, answer)