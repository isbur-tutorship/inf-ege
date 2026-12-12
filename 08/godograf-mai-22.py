# godograf-mai-22
k = 0
for a in "ОЭ":
    for b in "ОГЭИНФ":
        for c in "ОГЭИНФ":
            for d in "ОГЭИНФ":
                s = a+b+c+d+"НФ"
                if s.find("ИГ") != -1 and s.find("ОГЭ") == -1:
                    k+=1
print(k)