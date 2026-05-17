from typing import List

class Solution:
    def rotateElements(self, nums: List[int], k: int) -> List[int]:
        non_neg_elements = []
        n = len(nums)

        for i in range(n):

            e = nums[i]

            if e >= 0:
                non_neg_elements.append(e)

        m = len(non_neg_elements)
        rotated_list = [0] * m

        if m > 0:
            k = k % m if k >= m else k

            for i in range(m):
                idx = i - k
                idx = m + idx if idx < 0 else idx

                rotated_list[idx] = non_neg_elements[i]

            c = 0
            for i in range(n):
                if nums[i] > 0:
                    nums[i] = rotated_list[c]
                    c += 1

        return nums

nums = [-20, -13, 0, 24]
k = 76135

print(Solution().rotateElements(nums, k))