class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        maxlens: list[int] = []

        for i, n in enumerate(nums):
            localmax: int = 0

            for j, o in enumerate(nums[:i]):
                if o < n:
                    localmax = max(localmax, maxlens[j])
            
            maxlens.append(localmax + 1)

        return max(maxlens)