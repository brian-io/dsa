import random

def quickSelect(arr, k):
    """
    Returns he kth smallest element of list arr 
    For the median, use k = len(arr) // 2
    """
    if len(arr) == 1:
        return arr[0]
    
    pivot = random.choice(arr)

    lows = [el for el in arr if el < pivot]
    highs = [el for el in arr if el > pivot]
    pivots = [el for el in arr if el == pivot]

    # Recurse into the part that contains the kth smallest element
    if k < len(lows):
        return quickSelect(lows, k)
    elif k < len(lows) + len(pivots):
        return pivot # kth smallest element is one of the pivots
    else:
        return quickSelect(highs, k - len(lows) - len(pivots))
    
arr = [38, 27, 43, 3, 9, 82, 10, 5, 76, 4, 54, 5, 7, 11]
n = len(arr)
median = quickSelect(arr, n // 2)
print("Median :", median)
