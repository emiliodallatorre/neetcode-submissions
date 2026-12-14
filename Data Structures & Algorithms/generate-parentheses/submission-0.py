class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        dq = deque([("(", 1, 0)])
        results: list[str] = []

        while dq:
            res, opened, closed = dq.pop()

            if len(res) == n * 2:
                results.append(res)
                continue

            if opened < n: # can open more
                dq.append((res + "(", opened + 1, closed))
            
            if closed < opened:
                dq.append((res + ")", opened, closed + 1))

        return results