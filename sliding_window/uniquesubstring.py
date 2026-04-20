s = "xyzzaz"
n = len(s)
l = 0
k = 3 # substring size
li = []
for r in range(n):
    li.append(s[r]) 

    if r-l == k:
        li.pop(0)
        l+=1 

    if r-l+1 == k and len(set(li)) == k:
        print(li)