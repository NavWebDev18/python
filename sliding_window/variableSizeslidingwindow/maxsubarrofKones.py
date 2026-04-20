# you have given an array and you should find the max length of the sub array which has atmost K ones 
arr = [0,1,3,1,1,6,7,1,0,1] 
k = 2 
n = len(arr)
l = 0
temp = 0 
ans = 0
for r in range(n):
    if arr[r] == 1:
        temp += 1 

    while temp > k:
        if arr[l]== 1:
            temp -= 1 
        l+= 1

    ans = max(ans, r-l+1) 

print(ans)