def selectionSort(arr,n):
    for i in range(n-1):
        mini = i
        for j in range(i,n):
            if arr[j] < arr[mini]:
                arr[j],arr[mini] = arr[mini],arr[j]
    return arr

arr = list(map(int,input().split()))
n = len(arr)
sortedArr = selectionSort(arr,n)
print(sortedArr)