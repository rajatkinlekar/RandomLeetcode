import math
from typing import List


class Solution:
    def minimumCost(self, source: str, target: str, original: List[str], changed: List[str], cost: List[int]) -> int:

        n = len(original)

        def getMinCost(a: str, b: str) -> float:
            min_cost = math.inf

            for i in range(n):
                if original[i] == a and changed[i] == b:
                    min_cost = min(min_cost, cost[i])

            return min_cost

        m = len(source)
        ans = 0

        for i in range(m):
            a = source[i]
            b = target[i]

            if a != b:
                res = getMinCost(a, b)

                if res == math.inf:
                    return -1

                ans += res

        return int(ans)

source = "abcd"
target = "acbe"
original = ["a","b","c","c","e","d"]
changed = ["b","c","b","e","b","e"]
cost = [2,5,5,1,2,20]

print(Solution().minimumCost(source, target, original, changed, cost))