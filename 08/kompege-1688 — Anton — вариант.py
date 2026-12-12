# kompege-1688 — Anton — вариант
k=0
for x1 in "кснеия":
  for x2 in "еия":
    for x3 in "еия":
      for x4 in "еия":
        for x5 in "еия":
          for x6 in "еия":
            for x7 in "еия ":
              f=x1+x2+x3+x4+x5+x6+x7
              if f.count("е")<3 and f.count("и")<3 and f.count("я")<3 and len(f)>2:
                k+=1
print(k)