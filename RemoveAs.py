class Solution:
    def remove(self, s: str, i = 0) -> str:
        n = len(s)

        if i == n:
            return ""

        if s[i] != 'a':
            return s[i] + self.remove(s, i + 1)
        else:
            return self.remove(s, i + 1)



s = "abcad"
print(Solution().remove(s))

