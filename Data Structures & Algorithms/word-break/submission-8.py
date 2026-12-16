class Solution:
    def wordBreak(self, initial: str, wordDict: List[str]) -> bool:
        dq: deque = deque([0])
        seen: set = set()

        while dq:
            l = dq.pop()

            if len(initial) == l:
                return True

            for word in wordDict:
                if initial[l:].startswith(word) and l + len(word) not in seen:
                    dq.append(l + len(word))
                    seen.add(l + len(word))
        
        return False
        