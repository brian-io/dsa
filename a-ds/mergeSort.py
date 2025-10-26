def mergeSort(arr, left, right):
    if left == right:
        return 0
    
    mid = (left + right) // 2

    mergeSort(arr, left, mid)
    mergeSort(arr, mid+1, right)
    return merge(arr, left, mid, right)

def merge(arr, left, mid, right):
    temp_arr = [0] * len(arr)
    i = left
    j = mid + 1
    k = left

    while i <= mid and j <= right:
        if arr[i] <= arr[j]:
            temp_arr[k] = arr[i]
            i += 1
        else:
            temp_arr[k] = arr[j]
            j += 1
        k += 1

    while i <= mid:
        temp_arr[k] = arr[i]
        i += 1
        k += 1

    while j <= right:
        temp_arr[k] = arr[j]
        j += 1
        k += 1

    for i in range(left, right + 1):
        arr[i] = temp_arr[i]
    
    return arr



arr = [3, 5, 4, 54, 50, 7]
print(mergeSort(arr, 0, len(arr) - 1))

