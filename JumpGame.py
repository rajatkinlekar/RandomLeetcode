from typing import List

class Solution:
    def maxValue(self, nums: List[int]) -> List[int]:

        n = len(nums)

        # create the suffix min arr
        min_e = nums[n - 1]
        suffix_min = [0] * n

        for i in range(n - 1, -1, -1):
            min_e = min(min_e, nums[i])
            suffix_min[i] = min_e

        # create the prefix max arr
        max_e = nums[0]
        prefix_max = [0] * n

        for i in range(n):
            max_e = max(max_e, nums[i])
            prefix_max[i] = max_e

        ans = [0] * n

        i, j = 0, 1

        while j < n:

            if suffix_min[j] >= prefix_max[j - 1]:
                while i < j:
                    ans[i] = prefix_max[j - 1]
                    i += 1


            j += 1

        while i < n:
            ans[i] = prefix_max[j - 1]
            i += 1

        return ans

nums = [9, 30, 2]
print(Solution().maxValue(nums))






