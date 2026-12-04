class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        results: set[list[int]] = []

        def backtrack(current: list[bool], depth: int) -> None:
            results.append(current.copy())

            for i in range(depth, len(nums)):
                if i > depth and nums[i] == nums[i - 1]:
                    continue

                current.append(nums[i])
                backtrack(current, i+1)
                current.pop()
        
        backtrack([], 0)
        return results