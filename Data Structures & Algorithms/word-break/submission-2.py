class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dq: deque = deque([s])
        seen: set = set()

        while dq:
            s = dq.pop()

            if len(s) == 0:
                return True

            for word in wordDict:
                if s.startswith(word) and s.removeprefix(word) not in seen:
                    dq.append(s.removeprefix(word))
                    seen.add(s.removeprefix(word))
        
        return False
        