class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []

        vals: dict[int, list[str]] = {
            2:["a", "b", "c"],
            3: ["d", "e", "f"],
            4: ["g", "h", "i"],
            5: ["j", "k", "l"],
            6: ["m", "n", "o"],
            7: ["p", "q", "r", "s"],
            8: ["t", "u", "v"],
            9: ["w", "x", "y", "z"],
        }

        digitss: list[int] = [int(x) for x in digits]
        result: list[str] = []

        def backtrack(chars: str) -> None:
            if len(chars) < len(digitss):
                for char in vals[digitss[len(chars)]]:
                    charss = f"{chars}{char}"
                    backtrack(charss)
                    # chars = chars[:-1]
            else:
                result.append(chars)

        backtrack("")
        return result