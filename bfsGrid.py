from collections import deque

def shortest_path(grid):
    rows, cols = len(grid), len(grid[0])
    
    # Possible moves: right, down, left, up
    directions = [
        (0, 1, 'R'), 
        (1, 0, 'D'), 
        (0, -1, 'L'), 
        (-1, 0, 'U')
    ]
    
    # Starting and target positions
    start = (0, 0)
    target = (rows-1, cols-1)
    
    # Queue for BFS, tracking position and path
    queue = deque([(0, 0, '')])
    
    # Track visited cells to avoid revisiting
    visited = set([(0, 0)])
    
    while queue:
        r, c, path = queue.popleft()
        
        # Reached target
        if (r, c) == target:
            return path
        
        # Try all possible moves
        for dr, dc, move in directions:
            nr, nc = r + dr, c + dc
            
            # Check bounds, not visited, and not an obstacle
            if (0 <= nr < rows and 
                0 <= nc < cols and 
                grid[nr][nc] == 0 and 
                (nr, nc) not in visited):
                
                queue.append((nr, nc, path + move))
                visited.add((nr, nc))
    
    # No path found
    return ''

# Example usage
grid = [
    [0,0,1,1,0,1,0,0],
    [0,0,0,0,0,1,0,1],
    [1,0,1,0,0,0,0,1],
    [0,0,0,0,0,1,1,0],
    [0,0,0,0,1,0,0,0],
    [0,0,1,0,0,0,0,1],
    [1,0,1,0,0,0,0,0],
    [0,0,0,1,1,1,0,0]
]

result = shortest_path(grid)
print(result)