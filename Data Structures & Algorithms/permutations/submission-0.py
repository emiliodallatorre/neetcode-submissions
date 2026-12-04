class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        results: list[int] = []

        def backtrack(current: list[int]) -> None:
            if len(current) < len(nums):
                for num in nums:
                    if num not in current:
                        current.append(num)
                        backtrack(current)
                        current.pop()
            else:
                results.append(current.copy())

        backtrack([])

        return results