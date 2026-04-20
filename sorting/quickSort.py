def partition(arr,st,end):
    i = st-1
    pEle = arr[end]
    for j in range(st,end):
        if arr[j] <= pEle:
            i += 1 
            arr[i],arr[j] = arr[j],arr[i] 

    i+=1 
    arr[i],arr[end] = arr[end],arr[i]
    return i

def quickSort(arr,st,end):
    if st < end:
        pivotIdx = partition(arr,st,end)
        quickSort(arr,st,pivotIdx-1)
        quickSort(arr,pivotIdx+1,end) 

arr = list(map(int,input().split()))
quickSort(arr,0,len(arr)-1)
print(*arr)