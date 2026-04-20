def merge(arr,st,mid,end):
    i = st 
    j = mid+1 
    temp = []
    while i <= mid and j <= end:
        if arr[i] <= arr[j]:
            temp.append(arr[i])
            i+=1 
        else:
            temp.append(arr[j])
            j += 1 
    while i <= mid:
        temp.append(arr[i])
        i+=1
    
    while j <= end:
        temp.append(arr[j])
        j += 1 
    for ind in range(0,len(temp)):
        arr[ind+st] = temp[ind]

def mergeSort(arr,st,end):
    if st < end:
        mid = st + (end-st) //2
        mergeSort(arr,st,mid)
        mergeSort(arr,mid+1,end)
        merge(arr,st,mid,end)

arr = list(map(int,input().split()))
mergeSort(arr,0,len(arr)-1)
print(arr)