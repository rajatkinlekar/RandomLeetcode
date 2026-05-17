from typing import List

class Solution:
    def minRemoval(self, nums: List[int], k: int) -> int:
        n = len(nums)

        i, j = 0, 0
        nums.sort()
        max_len = 1

        while j < n:
            while nums[j] > k * nums[i]:
                i += 1


            if j > i:
                max_len = max(max_len, j - i + 1)
            j += 1

        return n - max_len


nums = [2, 1, 5]
k = 2

print(Solution().minRemoval(nums, k))