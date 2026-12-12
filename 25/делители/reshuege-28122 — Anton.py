# reshuege-28122 — Anton
A = range(489421, 489440+1)
for i in A:
  s=[];k=0
  for d in range(2,int(i**0.5)+1):
    if i%d==0:
      k+=2
      d2=i/d
      s.append(d)
      s.append(d2)
    if k>2:
      break
  if k==2:
    print(1,s[0],s[1],i)