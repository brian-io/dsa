import random

def quickSort(A, p, r):
    if p < r:
        q = randomized_partition(A, p, r)
        quickSort(A, p, q - 1) # recursively sort the low side
        quickSort(A, q + 1, r) # recursively sort the high side
    return A

def randomized_partition(A, p, r):
    # Choose a random pivot index between p and r (inclusive)
    pivot_index = random.randint(p, r)

    # Swap the randomly chosen pivot with the first element
    A[p], A[pivot_index] = A[pivot_index], A[p]

    # Now, partition the array using the standard partition function
    return partition(A, p, r)

def partition(A, p, r):
    piv = A[p]
    i = p 

    for j in range(p + 1, r + 1):
        if A[j] < piv:
            i += 1
            A[i], A[j] = A[j], A[i]

    A[p], A[i] = A[i], A[p]

    return i 

array = [32,213,43,5,7,7,4,554]
print(quickSort(array, 0, len(array) - 1))
 
