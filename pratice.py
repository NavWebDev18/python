def merge(a,st,mid,end):
    i = st 
    j = mid+1 
    temp = []
    while i <= mid and j <= end:
        if a[i] <= a[j]:
            temp.append(a[i])
            i += 1 
        else:
            temp.append(a[j]) 
            j += 1 
    if i <= mid:
        temp.extend(a[i:mid+1])
    if j <= end:
        temp.extend(a[j:end+1])
    for id in range(len(temp)):
        a[id+st] = temp[id]

def mergeSort(a, st,end):
    if st < end:
        mid = st + (end - st) // 2
        mergeSort(a,st,mid)
        mergeSort(a,mid+1,end)
        merge(a,st,mid,end)

a = list(map(int,input().split()))
mergeSort(a,0,len(a)-1)
print(a)