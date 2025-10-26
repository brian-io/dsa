def merge_sort(arr):
    # Base case: a list of zero or one element is already sorted.
    if len(arr) <= 1:
        return arr

    # Divide the array into two halves.
    mid = len(arr) // 2

    print("in left --- ", arr)
    left = merge_sort(arr[:mid])
    print("immediately after left +++ ",left)
    print()

    print("in right -+-+- ", arr)
    right = merge_sort(arr[mid:])
    print("imediately after right *** ", right)
    print()
    
    print("Done splitting ----------/ ", left, " /-------------/ ", right)
    print()
    # Merge the sorted halves.
    return merge(left, right)

def merge(left, right):
    print("-------------------------------in merge--------------------------------------------")

    merged = []
    i, j = 0, 0

    # Merge the two lists by comparing their elements.
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            # print("Left was merged", left[i])
            merged.append(left[i])
            i += 1
        else:
            # print("Right was merged", right[j])
            merged.append(right[j])
            j += 1

    # print("out of loop")
    # Append any remaining elements (one of these will be empty).
    merged.extend(left[i:])
    merged.extend(right[j:])
    
    return merged

# Example usage:
arr = [38, 27, 43, 3, 9, 82, 10, 5, 76, 4, 54, 5, 7, 11]
sorted_arr = merge_sort(arr)
print(sorted_arr)  # Output: [3, 9, 10, 27, 38, 43, 82]
