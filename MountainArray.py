import math
from typing import List


class Solution:
    def minNumberOfSeconds(self, mountainHeight: int, workerTimes: List[int]) -> int:
        l = 1
        r = max(workerTimes) * (mountainHeight * (mountainHeight + 1)) // 2

        ans = r

        def isMountainDestroyed(k: int) -> bool:

            cnt = 0

            for e in workerTimes:
                cnt += int((-1 + math.sqrt(1 + 8 * k / e)) / 2)

            return cnt >= mountainHeight

        while l <= r:
            m = l + ((r - l) // 2)

            isDestroyed = isMountainDestroyed(m)

            if isDestroyed:
                ans = m
                r = m - 1
            else:
                l = m + 1

        return ans

workersTime = [3, 2, 2, 4]
mountainHeight = 10

print(Solution().minNumberOfSeconds(mountainHeight, workersTime))
