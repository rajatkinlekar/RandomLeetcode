class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:

        n = len(nums)

        pref = dict()

        pref[0] = 0
        curr = 0

        for i in range(n):

            curr += nums[i]

            n = 1

            while n * k <= curr:

                 if curr - (n * k) in pref:
                     return True

                 n += 1


            pref[curr] = i + 1

        return False





nums = [23,2,4,6,7]
k = 6
print(Solution().checkSubarraySum(nums, k))