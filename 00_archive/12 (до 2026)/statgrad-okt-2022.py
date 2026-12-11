# statgrad-okt-2022
def my_print(A,B,C):
    for i in range(len(A)):
        print(A[i], "|", B[i], "|", C[i])

def f(s):
    while not "00" in s:
        s = s.replace("011", "20", 1)
        s = s.replace("022", "10", 1)
        s = s.replace("01", "220", 1)
        s = s.replace("02", "110", 1)
    return s

def save(s):
    s = "0"+s+"0"
    res = f(s)
    a = res.count("1")
    b = res.count("2")
    if a == b:
        S.append(s)
        A.append((
            a, 
            b
        ))
        R.append(res)

def loop(s, n, count1, count2):
    if n >= 1:
        if count1 > 0:
            loop(s+"1", n-1,count1-1,count2)
        if count2 > 0:
            loop(s+"2", n-1, count1, count2-1)
    else:
        save(s)
        
            

S = []
A = []
R = []

#n = 10
#loop("", n,n//2,n//2)
#my_print(S,A,R)

#print(S)
#print(A)
#print(R)
#for i in range(1, 100):
#    #s = '0' + "21"*i + '0'
#    s =  "21"*i
#    save(s)
#
#my_print(S, A, R)
#
#for i in range(len(A)):
#    if A[i][0] == 47:
#        print(A[i][1])

#s = "1"*45+"21"+"2"*45
#save(s)
#my_print(S,A,R)