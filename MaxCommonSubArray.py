from typing import List

class Solution:
    def findLength(self, nums1: List[int], nums2: List[int]) -> int:
        low = 1
        high = min(len(nums1), len(nums2))
        ans = -1

        if len(nums1) > len(nums2):
            bigger = nums1
            smaller = nums2
        else:
            bigger = nums2
            smaller = nums1

        while low <= high:
            mid = (low + high) // 2

            result = Solution().helper(bigger, smaller, mid)

            if result:
                ans = mid
                low = mid + 1
            else:
                high = mid - 1

        return ans


    def helper(self, bigger: List[int], smaller: List[int], l: int) -> bool:
        for i in range(len(bigger) - l + 1):
            subArr = bigger[i:i + l]  # O(l) operation
            if self.isPresent(smaller, subArr):
                return True
        return False



    def isPresent(self, nums2: List[int], subarray: List[int]) -> bool:


        i = 0
        j = 0

        while j < len(nums2):

            if nums2[j] == subarray[i]:
                i += 1
            else:
                i = 0

                if nums2[j] == subarray[i]:
                    i += 1

            if i > len(subarray) - 1:
                return True

            j += 1

        return False


sol = Solution()

nums1 = [1,0,1,0,0,0,0,0,1,1]
nums2 = [1,1,0,1,1,0,0,0,0,0]

print(sol.findLength(nums1, nums2))