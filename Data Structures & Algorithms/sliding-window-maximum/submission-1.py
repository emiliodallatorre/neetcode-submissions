from bisect import bisect_left, insort_left

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        current_window: list[int] = sorted(nums[:k])
        result: list[int] = [current_window[-1]]
        
        for i in range(len(nums) - k):
            j: int = i + k

            new_number: int = nums[j]
            number_to_remove: int = nums[i]

            if new_number != number_to_remove:
                current_window.pop(bisect_left(current_window, number_to_remove))
                insort_left(current_window, new_number)
            
            result.append(current_window[-1])

        return result


