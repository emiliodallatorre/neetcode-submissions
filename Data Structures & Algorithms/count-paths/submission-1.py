class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        memo: dict = {}
        
        def dfs(x: int, y: int) -> int:
            if x == m - 1 and y == n - 1:
                return 1
            
            result: int = 0

            if (x, y) in memo:
                return memo[(x, y)]

            if x < m - 1:
                result += dfs(x + 1, y)
            if y < n - 1:
                result += dfs(x, y + 1)
            
            memo[x,y] = result
            return memo[(x, y)]

        return dfs(0, 0)