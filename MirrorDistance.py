from typing import List

class Solution:
    def minMirrorPairDistance(self, nums: List[int]) -> int:

        def rev(n: int) -> int:
            ans = 0
            while n > 0:
                r = n % 10
                ans *= 10
                ans += r

                n = n // 10

            return ans

        n = len(nums)
        rev_map = dict()

        min_len = n

        for i in range(n):
            e = nums[i]
            rev_e = rev(e)

            if e in rev_map:
                min_len = min(min_len, i - rev_map[e])

            rev_map[rev_e] = i

        return min_len if min_len < n else -1


nums = [12,21,45,33,54]
print(Solution().minMirrorPairDistance(nums))





