DIRECTIONS: list[tuple] = [
    (0, 1),
    (1, 0),
    (0, -1),
    (-1, 0)
]

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows: int = len(grid)
        cols: int = len(grid[0])
        count: int = 0

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] > 0:
                    area: int = 1
                    grid[row][col] = 0
                    dq = deque([(row, col)])

                    while dq:
                        r, c = dq.popleft()
                        
                        for direction in DIRECTIONS:
                            nr: int = r + direction[0]
                            nc: int = c + direction[1]

                            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                                grid[nr][nc] = 0
                                area += 1
                                dq.append((nr, nc))

                    count = max(area, count)
        
        return count
