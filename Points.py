from typing import List

class Solution:
    def minGenerations(self, points: List[List[int]], target: List[int]) -> int:

        x, y, z = target[0], target[1], target[2]

        min_x, min_y, min_z = points[0][0], points[0][1], points[0][2]
        max_x, max_y, max_z = points[0][0], points[0][1], points[0][2]

        for point in points:
            min_x = min(min_x, point[0])
            min_y = min(min_y, point[1])
            min_z = min(min_z, point[2])

            max_x = max(max_x, point[0])
            max_y = max(max_y, point[1])
            max_z = max(max_z, point[2])


        if x < min_x or x >= max_x:
            return -1

        if y < min_y or y >= max_y:
            return  -1

        if z < min_z or z >= max_z:
            return -1

        new_gen_points = []
        gen = 0

        while True:

            points = points + new_gen_points
            n = len(points)

            for i in range(n):

                point_1 = points[i]

                x1, y1, z1 = point_1[0], point_1[1], point_1[2]

                if x1 == x and y1 == y and z1 == z:
                    return gen

                for j in range(i + 1, n):

                    point_2 = points[j]

                    x2, y2, z2 = point_2[0], point_2[1], point_2[2]

                    next_gen_x = (x1 + x2) // 2
                    next_gen_y = (y1 + y2) // 2
                    next_gen_z = (z1 + z2) // 2

                    if next_gen_x == x and next_gen_y == y and next_gen_z == z:
                        return gen + 1
                    else:
                        new_gen_points.append([next_gen_x, next_gen_y, next_gen_z])

            gen += 1





points = [[1,4,5],[3,0,0]]
target = [3, 2, 4]

print(Solution().minGenerations(points, target))