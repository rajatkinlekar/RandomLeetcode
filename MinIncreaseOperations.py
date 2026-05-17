class Solution:
    def minOperations(self, nums: list[int]) -> int:
        j = 0
        n = len(nums)
        ans = 0

        while j < n - 1:
            e = nums[j]

            if nums[j + 1] < nums[j]:
                min_e = nums[j + 1]

                while j < n - 1 and nums[j + 1] < e:
                    min_e = min(min_e, nums[j + 1])
                    j += 1

                ans += e - min_e

            j += 1

        return ans


nums = [16, 4, 19, 3]
print(Solution().minOperations(nums))
