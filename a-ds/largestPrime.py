def largest_prime_factor(n):
    """Find the largest prime factor of a given number n."""
    # Initialize the largest prime factor
    largest_factor = 1
    
    # Check if the number is divisible by 2
    while n % 2 == 0:
        largest_factor = 2
        n //= 2
    
    # Now n is odd, we can skip even numbers in our search
    factor = 3
    while factor * factor <= n:
        # Check if factor divides n
        while n % factor == 0:
            largest_factor = factor
            n //= factor
        factor += 2  # Move to next odd number
    
    # If n is greater than 1, it's a prime number itself
    if n > 1:
        largest_factor = n
    
    return largest_factor

# Calculate the largest prime factor of 148598777
result = largest_prime_factor(61877917031344124)
print(result)