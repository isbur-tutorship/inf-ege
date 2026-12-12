# reshuege-33104 — Anton
for n in range(289123456, 389123457):
  k=0 
  if n**0.5 == int(n**0.5):
    for d in range(2,int(n**0.5)):
      if n%d==0: k+=1; dn = d
      if k>1: break
    if k==1:
      print(n/dn)
        
    
    
      # Find remaining dividers
