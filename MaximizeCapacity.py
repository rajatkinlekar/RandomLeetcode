from typing import List

class Solution:
    def countStableSubArrays(self, nums: List[int]) -> int:
        n = len(nums)
        pref = [0] * n
        target_set = set()
        curr_sum = 0
        c = 0

        for i in range(n - 1):
            curr_sum += nums[i]

            if i >= 1:
                target = curr_sum - nums[i + 1]

                key = (nums[i + 1], target)

                target_set.add(key)


            pref[i] = curr_sum



        for e1, e2 in zip(nums, pref):
            if (e1, e2) in target_set:
                c += 1

        return c




capacity = [-4,4,0,0,-8,-4]

print(Solution().countStableSubArrays(capacity))
