# reshuege-27850 — Anton
a = 245690
#a = 5
#for i in range(a, 10):
for i in range(a,245757):
  k=0
  for d in range(2,int((i)**0.5)+1):
    if i%d==0:
      k+=1
    if k > 0:
      break
  if k==0:
    print(i-a+1, i)
    
  