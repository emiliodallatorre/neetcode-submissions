class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) < 4:
            return max(nums)

        memo: dict = {}
        
        def dfs(position: int, start: int) -> int: # max you can get from position and on
            opts: list[int] = []
            key: str = str(position) + "%" + str(start)

            if key in memo:
                return memo[key]

            if position + 1 == len(nums): # last element
                return 0 if start == 0 else nums[position]
            elif position + 2 == len(nums):
                return nums[position]
            elif position + 3 == len(nums):
                opts.append(dfs(position + 2, start))
            else:
                opts.append(dfs(position + 2, start))
                opts.append(dfs(position + 3, start))

            memo[key] = nums[position] + max(opts)
            return memo[key]

        return max(dfs(0, 0), dfs(1, 1), dfs(2, 2))
