def minimum_path_sum(triangle):
    # Create a copy of the triangle to store minimum path sums
    # We'll work bottom-up to avoid using extra space
    n = len(triangle)
    dp = [row[:] for row in triangle]  # Copy the triangle
    
    # Start from the second-to-last row and work upwards
    for i in range(n-2, -1, -1):
        for j in range(len(triangle[i])):
            # For each position, choose the minimum of the two possible paths below
            dp[i][j] += min(dp[i+1][j], dp[i+1][j+1])
    
    # The top element now contains the minimum path sum
    return dp[0][0]

# Given triangle
triangle = [
    [6],
    [7,6],
    [9,9,2],
    [9,1,5,7],
    [7,7,5,1,1],
    [4,7,7,9,1,5],
    [9,3,8,3,8,6,6],
    [3,7,3,3,2,6,9,1]
]

result = minimum_path_sum(triangle)
print(result)