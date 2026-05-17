from typing import List

class Solution:
    def maximizeSquareHoleArea(self, n: int, m: int, hBars: List[int], vBars: List[int]) -> int:
        hBars.sort()
        vBars.sort()

        c1 = c2 = 1
        max_c1 = max_c2 = 0

        for i in range(len(hBars) - 1):
            e1 = hBars[i]
            e2 = hBars[i + 1]

            if e1 != 1 and e1 != n + 2 and e2 != 1 and e2 != n + 2:
                if e2 == e1 + 1:
                    c1 += 1
                else:
                    max_c1 = max(max_c1, c1)
                    c1 = 1

        for i in range(len(vBars) - 1):
            e1 = vBars[i]
            e2 = vBars[i + 1]

            if e1 != 1 and e1 != m + 2 and e2 != 1 and e2 != m + 2:
                if e2 == e1 + 1:
                    c2 += 1
                else:
                    max_c2 = max(max_c2, c2)
                    c2 = 1


        max_c1 = max(max_c1, c1)
        max_c2 = max(max_c2, c2)

        c = min(max_c1, max_c2)

        return (c + 1) ** 2

n = 3
m = 13
hBars = [2,4,3]
vBars = [4,6,7,12,10,13,2]

print(Solution().maximizeSquareHoleArea(n, m, hBars, vBars))