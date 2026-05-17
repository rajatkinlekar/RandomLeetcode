from typing import List


class Solution:

    def getNumOfBouquets(self, bloomDay: List[int], k: int, day: int, n: int) -> int:
        c = 0
        count = 0

        for i in range(n):# x x - - x - x - - - - - x - - x x

            if bloomDay[i] > day:
                c = 0
            else:
                c += 1

            if c == k:
                count += 1
                c = 0

        return count

    def minDays(self, bloomDay: List[int], m: int, k: int) -> int:

        n = len(bloomDay)  # number of available flower after max(bloomDay) days

        # if the required number of flowers are greater than that of the available flowers
        if m * k > n or n < k:
            return -1
        else:
            low = 1  # minimum 1 day
            high = max(bloomDay)  # maximum max(bloomDay)th day
            sol = Solution()
            ans = -1

            while low <= high:
                mid = (low + high) // 2         #evaluate a mid which will be tested if satisfies the required num of days criteria

                numOfBouquets = sol.getNumOfBouquets(bloomDay, k, mid, n)

                if numOfBouquets < m:
                    low = mid + 1
                else:
                    ans = mid
                    high = mid - 1

        return ans

bloomDay = [5,37,55,92,22,52,31,62,99,64,92,53,34,84,93,50,28]
m = 8
k = 2

arr = [22, 32, 51, 42, 50, 20] # x x x - x x x x - x - x x - - x x
k = 2
days = 50

#print(Solution().getNumOfBouquets(arr, k, days, len(arr)))

print(Solution().minDays(bloomDay, m, k))

