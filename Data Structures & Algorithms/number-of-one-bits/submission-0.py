class Solution:
    def hammingWeight(self, n: int) -> int:
        count: int = 0

        while n >= 1:
            if n % 2:
                count += 1

            n = n // 2

        return count