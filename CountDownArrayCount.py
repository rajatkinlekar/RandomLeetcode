from typing import List

class Solution:
    def sol(self, nums: List[int], k: int) -> int:
        c = 0
        j = 0

        n = len(nums)

        while j < n:
            if nums[j] == k:

                i = j

                while j < n - 1 and nums[j] == nums[j + 1] + 1:
                    j += 1

                if j - i + 1 >= k:
                    c += 1

            j += 1

        return c

nums = [3,2,1,2,1]
k = 3
print(Solution().sol(nums, k))