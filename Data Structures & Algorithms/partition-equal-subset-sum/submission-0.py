class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        reachable: set = {0}
        total: int = 0

        for num in nums:
            reachable.update(map(lambda r: r + num, reachable.copy()))
            total += num

        return (total / 2) in reachable