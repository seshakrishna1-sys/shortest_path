from collections import deque

def shortest_path(grid, start, end):
    rows, cols = len(grid), len(grid[0])
    directions = [(1,0), (-1,0), (0,1), (0,-1)]

    queue = deque()
    queue.append((start[0], start[1], 0))
    visited = set()
    visited.add(start)

    while queue:
        r, c, dist = queue.popleft()

        if (r, c) == end:
            return dist

        for dr, dc in directions:
            nr, nc = r + dr, c + dc

            if (0 <= nr < rows and 0 <= nc < cols and
                grid[nr][nc] == 0 and (nr, nc) not in visited):

                visited.add((nr, nc))
                queue.append((nr, nc, dist + 1))

    return -1

# 0 = free path, 1 = obstacle
grid = [
    [0,0,1,0],
    [1,0,0,0],
    [0,0,1,0],
    [0,1,0,0]
]

start = (0, 0)
end = (3, 3)

print("Shortest Path Length:", shortest_path(grid, start, end))
