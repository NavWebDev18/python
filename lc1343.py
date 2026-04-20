# Given an array of integers arr and two integers k and threshold, 
# return the number of sub-arrays of size k 
# and average greater than or equal to threshold.
a =[2,2,2,2,5,5,5,8]
n = len(a)
k = 3 
th = 4 
l = 0 
temp = 0 
c = 0
for r in range(n):
    temp += a[r]

    if r-l == k:
        temp -= a[l]
        l += 1 
    
    if r-l+1 == k:
        avg = temp // k 
        if avg >= th:
            c += 1 
print(c)