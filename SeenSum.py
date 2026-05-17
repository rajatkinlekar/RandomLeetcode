class Solution:
    def centered(self, nums: list[int]) -> int:
        n = len(nums)


        c = 0

        for i in range(n):
            curr_sum = nums[i]
            seen = set()
            seen.add(nums[i])
            c += 1

            for j in range(i + 1, n):
                seen.add(nums[j])
                curr_sum += nums[j]

                if curr_sum in seen:
                    c += 1

        return c


nums = [-1, 1, 0]
print(Solution().centered(nums))