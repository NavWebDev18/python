# leetcode 704 problem


def binarySearch(arr,target):
    n =len(arr)
    l = 0 
    r = n-1 
    while(l <= r):
        mid = l + (r - l) // 2 
        if target ==  arr[mid]:
            return mid 
        elif target > arr[mid]:
            l = mid +1 
        else:
            r = mid - 1 
    return -1    


arr =  [2, 5, 6, 7, 9]
target = 7

index = binarySearch(arr,target)
print(index)