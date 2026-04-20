# maxsubarray of give size
li = [5,9,1,8,7] 
n = len(li)
l = 0 
tempsum = 0 
wsize = 3
max_sum = 0
for r in range(n):
    tempsum += li[r] 

    if r-l == wsize: # it maintains window size  i.e., if size > windowsize  then it recduces the size to windowsize
        tempsum -= li[l]
        l += 1
    
    if r-l+1 == wsize: 
        max_sum = max(max_sum,tempsum) 
print(max_sum)