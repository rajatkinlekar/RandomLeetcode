from typing import List

class Solution:
    def maxPointsInsideSquare(self, points: List[List[int]], s: str) -> int:
        n = len(points)
        tag_point_map = {}

        t = float("inf")

        for i in range(n):
            tag = s[i]
            point = points[i]
            x, y = point[0], point[1]

            side = max(abs(x), abs(y))

            if tag not in tag_point_map:
                tag_point_map[tag] = side
                t = side
            else:
                t = min(t, tag_point_map[tag])

        if t == float("inf"):
            return n

        cnt = 0

        for i in range(n):
            point = points[i]
            x, y = abs(point[0]), (point[1])

            side = max(x, y)

            if side <= t:
                cnt += 1

        return cnt

points = [[2,2],[-1,-2],[-4,4],[-3,1],[3,-3]]
s = "aaake"

print(Solution().maxPointsInsideSquare(points, s))





