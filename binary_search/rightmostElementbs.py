# find the index of the left most index of target if not return -1 arr= [1,2,2,2,2,3,4]

def rightMostTargetIndex(arr,target):
    l = 0 
    r = len(arr)-1 
    while(l <= r):
        mid = l + (r-l)//2
        if arr[mid] > target:
            r  = mid-1
        else:
            l = mid + 1
    if r < 0:
        return -1
    if arr[r] != target:
        return -1

    return r

arr = list(map(int,input().split()))
target = int(input())
index = rightMostTargetIndex(arr,target)
print(index)