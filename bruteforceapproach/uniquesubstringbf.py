s = "xyzzaz"
n = len(s)
for i in range(n):
    for j in range(i,n):
        a = []
        for k in range(i,j+1):
            a.append(s[k])
        if len(a)== 3 and len(set(a)) == 3: # length of substring == 3 and unique
            print(a)   


