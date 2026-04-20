# insert the element in the sorted array or list

def findIndex(arr,ele):
    l = 0
    r = len(arr)-1 

    while(l <= r):
        mid = l + (r-l)//2 
        if arr[mid] > ele:
            r = mid -1 
        else:
            l = mid +1 
    return l


arr = list(map(int,input().split()))
ele = int(input())

index = findIndex(arr,ele)
arr.insert(index,ele)
print(arr)