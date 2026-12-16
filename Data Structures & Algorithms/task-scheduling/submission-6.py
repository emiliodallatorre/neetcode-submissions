class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        heap: list[tuple[int, str]] = []
        dq: list[tuple[int, str]] = deque([])

        counter: dict[int, str] = Counter(tasks)
        for task, count in counter.items():
            heapq.heappush_max(heap, (count, task))
        
        nops: int = 0
        cycle: int = 0

        while heap or dq:
            cycle += 1

            if dq and cycle - dq[0][2] > n:
                count, task, _ = dq.popleft()
                heapq.heappush_max(heap, (count, task))

            if heap:
                count, task = heapq.heappop_max(heap)

                if count > 1:
                    dq.append((count - 1, task, cycle))

        return cycle