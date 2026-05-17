from typing import List

class Solution:
    def kthElement(self, a: List[int], b: List[int], k: int) -> int:

        m = len(a)
        n = len(b)

        low = 0
        high = min(m, n) - 1


        if n < m:
            (a, b) = (b, a)

        need = (m + n + 1) // 2

        while low <= high:
            mid1 = low + (high - low) // 2
            mid2 = need - mid1 - 1


            (l1, r1) = (mid1, mid1 + 1)
            (l2, r2) = (mid2, mid2 + 1)


            if a[l1] <= b[r2] and b[l2] <= a[r1]:
                return min(a[l1], b[l2])
            elif a[l1] > b[r2]:
                low = mid1 + 1
            else:
                high = mid1 - 1

        return -1

a = [1, 5, 7, 9, 10]
b = [12, 18]

sol = Solution()
print(sol.kthElement(a, b, 3))
