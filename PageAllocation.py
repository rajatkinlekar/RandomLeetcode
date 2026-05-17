from typing import List


class Solution:
    def getNumberOfStudents(self, pages: List[int], maximumPagesCount: int) -> int:

        pagesCount = 0
        index = -1
        studentCount = 0

        for i in range(len(pages)):
            pagesCount += pages[i]

            if pagesCount > maximumPagesCount:
                studentCount += 1
                pagesCount = pages[i]
                index = i - 1

        if index < len(pages) - 1:
            studentCount += 1

        return studentCount

    def minAllocation(self, pages: List[int], k: int) -> int:
        n = len(pages)
        ans = -1

        if k > n:
            return -1

        if k < 2:
            return min(pages)

        pages.sort()

        low = max(pages)
        high = 0

        for i in range(n - 1, k - 2, -1):
            high += pages[i]

       # high = sum(pages)
        while low <= high:
            mid = low + (high - low) // 2

            numberOfStudents = Solution().getNumberOfStudents(pages, mid)

            if numberOfStudents <= k:
                if numberOfStudents == k:
                    ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return ans

pages = [15, 10, 19, 10, 5, 18, 7]
k = 5

print(Solution().minAllocation(pages, k))