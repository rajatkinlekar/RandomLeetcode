from typing import List

class Solution:
    def mergeAdjacent(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = []

        for i in range(n):
            t = nums[i]
            if ans and t == ans[-1]:
                while ans and t == ans[-1]:
                    t = ans.pop() * 2


                ans.append(t)
                continue

            ans.append(nums[i])

        return ans


nums = [2, 1, 1, 2]
print(Solution().mergeAdjacent(nums))