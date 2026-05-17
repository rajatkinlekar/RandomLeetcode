from typing import List

class Solution:
    def countCompleteSubarrays(self, nums: List[int]) -> int:

        n = len(nums)
        seen = dict()

        for i in range(n):
            seen[nums[i]] = seen.get(nums[i], 0) + 1

        i = 0
        j = 0
        k = len(seen)
        seen = dict()
        c = 0

        while j < n:

            seen[nums[j]] = seen.get(nums[j], 0) + 1

            while i <= j and len(seen) == k:
                c += n - j

                freq = seen.get(nums[i])

                if freq > 1:
                    seen[nums[i]] = freq - 1
                else:
                    del seen[nums[i]]

                i += 1

            j += 1

        return c

nums = [1, 3, 1, 2, 2]
print(Solution().countCompleteSubarrays(nums))
