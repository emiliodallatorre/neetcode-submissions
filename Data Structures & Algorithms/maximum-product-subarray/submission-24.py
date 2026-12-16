class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        current_mi: int = nums[0]
        current_ma: int = nums[0]
        mi: int = nums[0]
        ma: int = nums[0]

        for num in nums[1:]:
            opts: tuple[int] = (num, current_ma * num, current_mi * num)
            current_mi = min(opts)
            current_ma = max(opts)

            ma = max(ma, current_ma)
        
        return ma