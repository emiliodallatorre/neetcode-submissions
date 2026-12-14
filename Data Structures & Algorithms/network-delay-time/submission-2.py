class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        distances: dict[int, int] = dict.fromkeys(range(1, n + 1), -1)
        print(distances)
        adjacency: dict[int, list[tuple[int, int]]] = defaultdict(list)

        heap: list[tuple[int, int]] = [(0, k)] # distance, node
        distances[k] = 0

        for time in times:
            start, end, time = time
            adjacency[start].append((end, time))

        while heap:
            dist, node = heapq.heappop(heap)

            if -1 < distances[node] < dist:
                continue

            for neighbour, time in adjacency[node]:
                if distances[neighbour] > time + distances[node] or distances[neighbour] < 0:
                    distances[neighbour] = time + distances[node]
                    heapq.heappush(heap, (time, neighbour))

        
        if any([distances[distance] < 0 for distance in distances]):
            return -1

        return max(distances.values())
            