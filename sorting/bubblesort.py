def bubbleSort(arr):
    n = len(arr)
    for i in range(n-1):
        didSwaped = False
        for j in range(n-i-1):
            if arr[j] > arr[j+1]:
                arr[j],arr[j+1] = arr[j+1],arr[j]
                didSwaped = True
        if not didSwaped:
            return arr

    return arr

arr = list(map(int, input().split()))
sorted_array = bubbleSort(arr)
print(sorted_array)