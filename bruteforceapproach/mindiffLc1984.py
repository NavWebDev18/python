a = [9,4,1,7]
a.sort() 
n = len(a) 
w = 2
ans = []
for i in range(n):
    for j in range(i,n):
        temp = []
        for k in range(i,j+1):
            temp.append(a[k]) 
        
        if len(temp) == w:
            ans.append(max(temp) - min(temp))
print(min(ans))