class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        toAdd: int = len(digits) - 1

        while True:
            if toAdd < 0:
                digits.insert(0, 1)
                break
            elif digits[toAdd] == 9:
                digits[toAdd] = 0
                toAdd -= 1
            else:
                digits[toAdd] += 1
                break
        
        return digits