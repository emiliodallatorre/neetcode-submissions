class Solution:
    def rob(self, nums: List[int]) -> int:
        memo: dict = {}
        
        def dfs(position: int) -> int: # return max expected robbery
            if position + 2 >=len(nums):
                return nums[position]

            if position in memo:
                return memo[position]
            
            opts: list[int] = []
            if position + 2 < len(nums):
                opts.append(dfs(position + 2))
            if position + 3 < len(nums):
                opts.append(dfs(position + 3))

            memo[position] = nums[position] + max(opts)
            return memo[position]
        
        return max(dfs(0), dfs(1) if len(nums) > 1 else -1)