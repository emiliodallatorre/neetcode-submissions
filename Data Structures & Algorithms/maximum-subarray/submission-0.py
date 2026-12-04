class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum: int = max(-10001, nums[0])
        cur_sum: int = nums[0]

        for num in nums[1:]:
            cur_sum = max(num, cur_sum + num)
            max_sum = max(max_sum, cur_sum)

        return max_sum