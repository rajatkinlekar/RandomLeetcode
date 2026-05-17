from typing import List


def getNumberOfSplits(nums: List[int], capacity: int, k: int) -> int:

    currSum = 0
    splits = 0
    idx = -1

    for i in range(len(nums)):

        if nums[i] > capacity:
            return k + 1

        currSum += nums[i]

        if currSum > capacity:
            idx = i - 1
            currSum = nums[i]
            splits += 1

    if idx != -1 and idx < len(nums) - 1:
        splits += 1

    return splits


class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        low = 0
        high = sum(nums)
        ans = 0


        while low <= high:
            mid = low + (high - low) // 2

            splits = getNumberOfSplits(nums, mid, k)

            if splits <= k:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return ans


sol = Solution()

ans = sol.splitArray([1, 4, 4], 3)
print(ans)