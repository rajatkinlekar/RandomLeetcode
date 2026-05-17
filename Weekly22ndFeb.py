class Solution:
    def isDigitorialPermutation(self, n: int) -> bool:

        s = 0
        n_digit_freq = dict()
        s_digit_freq = dict()

        while n > 0:
            r = n % 10

            n_digit_freq[r] = n_digit_freq.get(r, 0) + 1

            if r == 0:
                s += 1
            else:
                prod = 1

                for i in range(1, r + 1):
                    prod *= i

                s += prod

            n = n // 10

        while s > 0:
            r = s % 10
            s_digit_freq[r] = s_digit_freq.get(r, 0) + 1

            s = s // 10

        if len(n_digit_freq) != len(s_digit_freq):
            return False

        for key in n_digit_freq.keys():
            if key not in s_digit_freq:
                return False
            else:
                if n_digit_freq[key] != s_digit_freq[key]:
                    return False

        return True

    def maximumXor(self, s: str, t: str) -> str:

        sc1, sc2 = 0, 0
        c1, c2 = 0, 0

        for i in range(len(s)):

            if s[i] == '0':
                sc1 += 1
            else:
                sc2 += 1

            if t[i] == '0':
                c1 += 1
            else:
                c2 += 1


        if c1 == sc2 and c2 == sc1:
            ans = ""
            for i in range(len(s)):
                ans += '1'


            return ans

        i = 0

        while c1 > 0 and c2 > 0:

            if s[i] == '0':
                c2 -= 1
            else:
                c1 -= 1

            i += 1

        ans = ""

        for j in range(i):
            ans += "1"

        if i < len(s):
            if c1 > 0:
                ans += s[i:]
            else:
                for j in range(i, len(s)):
                    if s[j] == '0':
                        ans += '1'
                    else:
                        ans += '0'


        return ans


s = "0101"
t = "1001"

ans = Solution().maximumXor(s, t)
print(ans)
