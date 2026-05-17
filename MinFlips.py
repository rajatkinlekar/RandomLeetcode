class Solution:
    def minFlips(self, s: str) -> int:

        n = len(s)

        if n < 3:
            return 0

        c0, c1 = 0, 0
        C0, C1 = 0, 0

        for i in range(n):
            if s[i] == '0':

                if 1 <= i <= n - 2:
                    c0 += 1

                C0 += 1
            else:
                if 1 <= i <= n - 2:
                    c1 += 1

                C1 += 1

        if s[0] == '1' and s[n-1] == '1' and c1 < 2:
            return 0

        op = 0

        if s[0] != '1':
            op += 1

        if s[n - 1] != '1':
            op += 1

        return min(C0, C1 - 1, op + c1)

s = "1010"

print(Solution().minFlips(s))