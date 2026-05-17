class Solution:
    def countBinarySubstrings(self, s: str) -> int:
        prev, curr = 0, 0
        cnt = 0

        for i in range(len(s)):

            if i == 0 or s[i] == s[i - 1]:
                curr += 1
            else:
                cnt += min(curr, prev)
                prev = curr
                curr = 1


        return cnt + min(curr, prev)



s = "00110011"
print(Solution().countBinarySubstrings(s))