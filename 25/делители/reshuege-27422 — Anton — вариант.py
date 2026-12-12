# reshuege-27422 — Anton — вариант
for i in range(174457, 174506):
  s=[];k=0
  for d in range(2,i//2+1):
    if i%d==0:
      s.append(d)
      k+=1 
  if k==2:
      print(s[0],s[1])
        
        
                  