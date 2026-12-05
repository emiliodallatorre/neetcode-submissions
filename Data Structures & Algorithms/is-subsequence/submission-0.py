class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        for char in t:
            if len(s) and char == s[0]:
                s = s[1:]

                if len(s) == 0:
                    break

        return len(s) == 0