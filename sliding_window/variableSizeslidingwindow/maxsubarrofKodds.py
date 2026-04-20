# you have given an array and you should find the max length of the sub array which has atmost K odds
a = [12,1,3,1,1,6,7,1,8,1]
k = 2 
l = 0 
n = len(a)
temp = 0 
ans = 0 

for r in range(n):
    if a[r] % 2 != 0:
        temp += 1 

    while temp > k:
        if a[l] % 2 != 0:
            temp -= 1 
        l += 1
    ans = max(ans,r-l+1)
print(ans)