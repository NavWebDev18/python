def insertionSort(arr,n):
    for i in range(n):
        j = i 
        while j > 0 and arr[j-1] > arr[j]:
            arr[j],arr[j-1] = arr[j-1],arr[j]
            j -= 1
    return arr

arr = list(map(int,input().split()))
n = len(arr)
sortedArr = insertionSort(arr,n)
print(sortedArr)