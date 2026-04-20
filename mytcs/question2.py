n,k = map(int,input().split())

arr = list(range(1,n+1))
index = 0 

while len(arr) > 1:
    index = (index + k-1) % len(arr)
    arr.pop(index) 

print(arr[0])

'''
12345 i = 1 
1345 i = 2 
135 i = 0
35 i = 1
3 loop end 
print 3 

'''