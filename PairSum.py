from typing import List

class Solution:
    def minMoves(self, nums: List[int], limit: int) -> int:

        n = len(nums)

        max_l = 0

        max_range = [0, 0]

        for i in range(n // 2):
            e1 = nums[i]
            e2 = nums[n - 1 - i]

            min_val = min(e1, e2) + 1
            max_val = max(e1, e2) + limit

            l = max_val - min_val

            if l > max_l:
                print(e1, e2)
                max_l = l
                max_range = [min_val, max_val]

        c = 0
        for i in range(n // 2):
            pair_sum = nums[i] + nums[n - 1 - i]

            if pair_sum > max_range[1] or pair_sum < max_range[0]:
                c += 1

        return c





nums = [28, 50, 76, 80, 64, 30, 32, 84, 53, 8]
limit = 84
print(Solution().minMoves(nums, limit))
