class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dq: deque = deque([s])
        seen: set = set()

        while dq:
            s = dq.pop()

            if len(s) == 0:
                return True

            for word in wordDict:
                if s.startswith(word) and len(s) - len(word) not in seen:
                    dq.append(s[len(word):])
                    seen.add(len(s) - len(word))
        
        return False
        