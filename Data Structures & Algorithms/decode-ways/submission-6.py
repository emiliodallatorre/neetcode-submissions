class Solution:
    def numDecodings(self, s: str) -> int:
        opts: int = 0
        memo: dict = {}

        def valid_two_char(s: str) -> bool:
            return int(s[0]) * 10 + int(s[1]) <= 26 and int(s[0]) > 0

        def dfs(s: str) -> int:
            if s in memo:
                print(s, memo[s])
                return memo[s]

            result: int = -1

            if len(s) == 1:
                result = 0 if int(s) == 0 else 1
            elif len(s) == 2:
                result = 0
                if int(s[0]) > 0 and valid_two_char(s):
                    result += 1
                if int(s[0]) > 0 and int(s[1]) > 0:
                    result += 1
            else:
                result = 0

                if s[0] == 0:
                    return 0
                if len(s) >= 2 and valid_two_char(s[:2]):
                    result += dfs(s[2:])
                if int(s[0]) > 0:
                    result += dfs(s[1:])

            memo[s] = result
            print(s, memo[s])
            return result

        return dfs(s)

            
