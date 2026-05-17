from typing import List

class Solution:
    def isTrionic(self, nums: List[int]) -> bool:
        n = len(nums)
        i = 0

        while i < n - 1:
            if nums[i] > nums[i + 1]:
                break
            i += 1

        if i == n:
            return False

        while i < n - 1:
            if nums[i] < nums[i + 1]:
                break
            i += 1

        if i == n:
            return False

        while i < n - 1:
            if nums[i] > nums[i + 1]:
                return False
            i += 1

        return True

    def mono(self, n : int):

        b, r = 0, 0

        while n > 0:
            r += n % 2
            n = n // 2
            b += 1

        return b + 1 if r == b else b


nums = [1,3,5,4,2,6]

print(Solution().mono(10))