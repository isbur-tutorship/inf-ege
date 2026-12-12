# reshuege-27424
f=open("27_0_27424.txt")
n=int(f.readline())
t=f.readlines()
y=[]
summ=0
minimum=10001

for i in range (0, n):
  s=t[i].split()
  z=int(s[0])
  v=int(s[1])
  summ+=max(z,v)
  l=abs(z-v)
  y.append(l)
  if l%3!=0:
    minimum=min(minimum, l)
if summ%3 !=0:
  print(summ)
else:
  print(summ-minimum)
    
  
  
  pass