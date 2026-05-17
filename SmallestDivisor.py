import math
from typing import List


class Solution:

    def getSum(self, nums: List[int], divisor: int) -> int:
        currSum = 0

        for e in nums:
            currSum += math.ceil(e / divisor)

        return currSum

    def smallestDivisor(self, nums: List[int], threshold: int) -> int:
        low = 0
        high = max(nums)
        ans = -1

        while low <= high:
            mid = low + (high - low) // 2

            currSum = Solution().getSum(nums, mid)

            cond = currSum <= threshold

            if cond:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return ans


sol = Solution()

nums = [1, 2, 5, 9]
threshold = 6

print(sol.smallestDivisor(nums, threshold))