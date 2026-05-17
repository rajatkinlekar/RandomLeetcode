class Solution:
    def minimumDeleteSum(self, s1: str, s2: str) -> int:

        removed_indices = []

        m = len(s1)
        n = len(s2)

        min_val = 0

        for char in s1:
            min_val += ord(char)

        for char in s2:
            min_val += ord(char)

        for i in range(m):

            j = 0

            while j < n and s1[i] != s2[j]:

                j += 1





s1 = 'delete'
s2 = 'leet'

print(Solution().minimumDeleteSum(s1, s2))