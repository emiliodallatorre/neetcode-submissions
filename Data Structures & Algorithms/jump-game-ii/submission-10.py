class Solution:
    def jump(self, nums: List[int]) -> int:
        current_end: int = 0
        farthest: int = 0
        jumps: int = 0

        for i in range(len(nums) - 1):
            farthest = max(nums[i] + i, farthest)

            if i == current_end:
                current_end = farthest
                jumps += 1

        return jumps