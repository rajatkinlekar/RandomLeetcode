from typing import List

class Solution:
    def minTimeToVisitAllPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        final_count = 0

        for i in range(n - 1):
            x1, y1 = points[i][0], points[i][1]
            x2, y2 = points[i + 1][0], points[i + 1][1]
            steps = 0

            while x1 != x2 or y1 != y2:
                if x1 != x2:
                    if x2 > x1:
                        x1 += 1
                    else:
                        x1 -= 1

                if y1 != y2:
                    if y2 > y1:
                        y1 += 1
                    else:
                        y1 -= 1

                steps += 1

            final_count += steps

        return final_count


points = [[1,1],[3,4],[-1,0]]

print(Solution().minTimeToVisitAllPoints(points))