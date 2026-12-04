class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        memo: dict = {}

        def dfs(position: int) -> int:
            if position +2 >= len(cost):
                return cost[position]

            if position in memo:
                return memo[position]
            
            memo[position] = cost[position] + min(dfs(position + 1), dfs(position + 2))
            return memo[position]
        
        return min(dfs(0), dfs(1))