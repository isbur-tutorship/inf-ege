# reshuege-27422 — Anton
for i in range(174457, 174506):
  s=[]
  for d in range(2,i//2+1):
    if i%d==0:
      s.append(d)
  if len(s)==2:
      print(s)
        
        
                  