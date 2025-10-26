def count_ways(target, nums):
    # Initialize dynamic programming array
    ways = [0] * (target + 1)
    ways[0] = 1  # Base case: one way to make 0
    
    # For each number in set, update possible ways
    for num in nums:
        for j in range(num, target + 1):
            ways[j] += ways[j - num]
    
    return ways[target]

# Set of numbers
nums = [1,2,4,5,6,10,11,13,14,17,19]
target = 197

result = count_ways(target, nums)
print(result)