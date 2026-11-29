class Solution:
    def minWindow(self, s: str, t: str) -> str:
        i, j = 0, len(t)

        chars_in_t: Counter = Counter(t)
        chars_in_shortest: Counter = Counter(s[i:j])
        chars_in_shortest.subtract(chars_in_t)

        missing_chars: set[str] = set(filter(lambda char: chars_in_shortest[char] < 0, chars_in_shortest.keys()))

        shortest_str: str = None

        while j <= len(s) and i <= len(s):
            if not len(missing_chars):
                if shortest_str is None or len(shortest_str) > j - i:
                    shortest_str = s[i:j]

                chars_in_shortest[s[i]] -= 1
                if chars_in_shortest[s[i]] < 0:
                    missing_chars.add(s[i])
                i += 1

                while j - i < len(t):
                    j += 1
            else:
                if j < len(s):
                    chars_in_shortest[s[j]] += 1

                    if chars_in_shortest[s[j]] >= 0:
                        missing_chars.discard(s[j])
                j += 1

                if shortest_str is not None:
                    while j - i > len(shortest_str):
                        chars_in_shortest[s[i]] -= 1
                        if chars_in_shortest[s[i]] < 0:
                            missing_chars.add(s[i])

                        i += 1

        return shortest_str if shortest_str is not None else ""