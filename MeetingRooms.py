from typing import List

class Solution:
    def minRoomsRequired(self, A: List[List[int]]) -> int:
        A.sort(key=lambda meeting: meeting[0])
        i = 0
        j = 1
        n = len(A)
        c = 1

        while j < n:

            if A[i][0] < A[j][0] < A[i][1]:
                c += 1
                j += 1
            else:
                i += 1

                if i == j:
                    j += 1


        return c


meetings = [[1, 18],
            [18, 23],
            [15, 29],
            [4, 15],
            [2, 11],
            [5, 13]]

print(Solution().minRoomsRequired(meetings))


