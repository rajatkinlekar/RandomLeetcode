from typing import List

class Solution:
    def findLengthOfShortestSubarray(self, arr: List[int]) -> int:

        n = len(arr)
        # pre computation of increasing and decreasing subarray

        asc_arr_1 = [True]

        for i in range(0, n - 1):
            e1 = arr[i]
            e2 = arr[i + 1]

            val = asc_arr_1[len(asc_arr_1) - 1] and e2 >= e1
            asc_arr_1.append(val)

        asc_arr_2 = [True] * n

        for i in range(n - 1, 0, -1):
            e1 = arr[i]
            e2 = arr[i - 1]

            val = asc_arr_2[i] and e2 <= e1

            asc_arr_2[i - 1] = val

        def check(l: int) -> bool:
            i = 0
            j = l - 1

            while j < n:
                condA = asc_arr_1[i - 1] if i > 0 else True
                condB = asc_arr_2[j + 1] if j < n - 1 else True

                condC = arr[i - 1] <= arr[j + 1] if i > 0 and j < n - 1 else True

                if condA and condB and condC:
                    return True

                i += 1
                j += 1

            return False

        low = 0
        high = n - 1

        min_len = 0

        while low <= high:
            mid = low + (high - low) // 2

            if check(mid):
                min_len = mid
                high = mid - 1
            else:
                low = mid + 1


        return min_len


arr = [1, 2, 3]
print(Solution().findLengthOfShortestSubarray(arr))




