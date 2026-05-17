from typing import List

class Solution:
    def maxNumberOfFamilies(self, n: int, reservedSeats: List[List[int]]) -> int:
        reserved = set()

        max_row = reservedSeats[0][0]

        for rs in reservedSeats:

            row = rs[0]
            col = rs[1]

            max_row = max(max_row, row)
            reserved.add((row, col))

        c = 0

        for i in range(1, max_row + 1):

            left = True
            middle = True
            right = True


            #left
            for j in range(2, 6):
                if (i, j) in reserved:
                    left = False
                    break

            if left:
                c += 1

            #right
            for j in range(6, 10):
                if (i, j) in reserved:
                    right = False
                    break

            if right:
                c += 1

            if not left and not right:
                # middle
                for j in range(4, 8):
                    if (i, j) in reserved:
                        middle = False
                        break

                if middle:
                    c += 1




        return c + ((n - max_row) * 2)

n = 2
reservedSeats = [[2,1],[1,8],[2,6]]

print(Solution().maxNumberOfFamilies(n, reservedSeats))

