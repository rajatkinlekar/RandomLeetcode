class Solution:
    def minCost(self, nums: list[int], queries: list[list[int]]) -> list[int]:

        n = len(nums)

        directions = []

        for i in range(n):
            if i == 0:
                directions.append('R')
            elif i == n - 1:
                directions.append('L')
            else:
                if abs(nums[i] - nums[i - 1]) <= abs(nums[i] - nums[i + 1]):
                    directions.append('L')
                else:
                    directions.append('R')

        prefix = [0] * n

        for i in range(1, n):
            if directions[i - 1] == 'R':
                prefix[i] = prefix[i - 1] + 1
            else:
                prefix[i] = prefix[i - 1] + abs(nums[i] - nums[i - 1])

        suffix = [0] * n

        for i in range(n - 2, -1, -1):
            if directions[i + 1] == 'L':
                suffix[i] = suffix[i + 1] + 1
            else:
                suffix[i] = suffix[i + 1] + abs(nums[i] - nums[i + 1])

        ans = []
        for query in queries:
            l, r = query[0], query[1]

            if l <= r:
                val = prefix[r] - prefix[l]
            else:
                val = suffix[r] - suffix[l]

            ans.append(val)

        return ans



nums = [-5, -2, 3]
queries = [[0, 2]]

print(Solution().minCost(nums, queries))