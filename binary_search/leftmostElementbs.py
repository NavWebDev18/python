# find the index of the left most index of target if not return -1 # arr = [1,2,2,2,2,3,3]
def leftmostTargetIndex(arr,target):
    l = 0
    r = len(arr)-1 
    while(l <= r):
        mid = l + (r-l)//2 
        if arr[mid] >= target:
            r = mid -1  
        else:
            l = mid+1 
    if l == len(arr): #edge case1: if element is not found, and element is greater then arr[-1] then l value become more then array length  
        return -1
    if arr[l] != target:  # edge case2 if element is less than arr[0] then l val become 0 ie., arr[0] != target
        return -1
    return l

arr = list(map(int,input().split()))
target = int(input())
index = leftmostTargetIndex(arr,target)
print(index)
