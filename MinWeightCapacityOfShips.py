from typing import List

class Solution:

    def getNumberOfDays(self, weights: List[int], capacity: int) -> int:

        daysRequired = 0
        load = 0
        index = 0

        for i in range(len(weights)):

            load += weights[i]

            if load > capacity:
                index = i - 1
                daysRequired += 1
                load = weights[i]

        if index < len(weights) - 1:
            daysRequired += 1

        return daysRequired



    def shipWithinDays(self, weights: List[int], days: int) -> int:
        low = max(weights)
        high = sum(weights)
        ans = -1

        while low <= high:
            mid = low + (high - low) // 2

            dayRequires = Solution.getNumberOfDays(self, weights, mid)

            if dayRequires <= days:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return ans


weights = [1,2,3,4,5,6,7,8,9,10]
days = 5

print(Solution().shipWithinDays(weights, days))