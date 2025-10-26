def integer_square_root(n):
    """
    Find the integer square root of a large number using binary search.
    Returns the closest integer to the actual square root.
    """
    if n < 0:
        raise ValueError("Cannot calculate square root of negative number")
    
    if n == 0:
        return 0
    
    # Binary search for the square root
    left = 1
    right = n
    result = 0
    
    while left <= right:
        mid = (left + right) // 2
        mid_squared = mid * mid
        
        if mid_squared == n:
            # Exact square root found
            return mid
        elif mid_squared < n:
            # Move right to search for larger values
            left = mid + 1
            # Keep track of the current best approximation
            result = mid
        else:
            # Move left to search for smaller values
            right = mid - 1
    
    # Check if rounding up is closer to the true square root
    if (result + 1) ** 2 - n < n - result ** 2:
        return result + 1
    else:
        return result

# The large number to find the square root of
large_num = 77224970759947041469065342743860236938428225615733347202769081170408684864539799822882421352446368520674005879308963977218850543667309186379815915995915177032723683480671614139226567974434024782175410

# Calculate the square root
sqrt_result = integer_square_root(large_num)

# Output the result as a string
print(str(sqrt_result))