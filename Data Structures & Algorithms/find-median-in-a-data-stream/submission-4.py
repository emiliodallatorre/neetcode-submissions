import bisect


class MedianFinder:
    lower: list[int]
    upper: list[int]

    def __init__(self):
        self.lower = deque([])
        self.upper = deque([])

    def addNum(self, num: int) -> None:
        # 1. Decide where to put
        if (not self.lower or num <= self.lower[-1]):
            self.lower.insert(bisect.bisect(self.lower, num), num)
        else:
            self.upper.insert(bisect.bisect(self.upper, num), num)

        # 2. Balance lists
        if len(self.upper) > len(self.lower):
            self.lower.append(self.upper.popleft())
        elif len(self.lower) - 1 > len(self.upper):
            self.upper.appendleft(self.lower.pop())

    def findMedian(self) -> float:

        if len(self.lower) == len(self.upper):
            return (self.lower[-1] + self.upper[0]) / 2
        else:
            return self.lower[-1]