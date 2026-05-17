from math import floor

class Solution:
    def vowelConsonantScore(self, s: str) -> int:
        c, v = 0, 0

        for ch in s:

            idx = ord(ch) - ord('a')

            if ch == ' ' or idx < 0 or idx > 25:
                continue

            if ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u':
                v += 1
            else:
                c += 1

        return floor(v / c) if c > 0 else 0

s = "cooear"

print(Solution().vowelConsonantScore(s))