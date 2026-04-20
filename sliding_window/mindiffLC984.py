a = [9,4,1,7]
a.sort()
n = len(a)
l = 0 
temp = []
ans = []
k = 2
for r in range(n):
    temp.append(a[r]) 

    if r-l == k:
        temp.pop(0)
        l+=1 

    if r-l+1 == k:
        ans.append(max(temp) - min(temp)) 
print(min(ans))
