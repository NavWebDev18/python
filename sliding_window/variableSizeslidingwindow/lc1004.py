#Given a binary array nums and an integer k,
#  return the maximum number of consecutive 1's in the array if you can flip at most k 0's.
a = [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1]
k = 3
l = 0 
temp = 0 
ans = 0 
n = len(a)
for r in range(n):
    if a[r] == 0:
        temp += 1 

    while temp > k:
        if a[l] == 0:
            temp -= 1 
        l+=1  

    ans = max(ans,r-l+1) 

print(ans)

