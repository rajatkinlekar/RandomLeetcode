from typing import List

class Solution:
    def solveQueries(self, nums: List[int], queries: List[int]) -> List[int]:
        indices_map = dict()

        n = len(nums)

        #grouping indices
        for i in range(n):

            e = nums[i]

            if e not in indices_map:
                indices_map[e] = [i]
            else:
                indices_map[e].append(i)


        ans = []
        for query in queries:
            el = nums[query]

            indices = indices_map[el]

            l = len(indices)

            if l == 1:
                ans.append(-1)

            else:
                #search for index using binary search
                i = 0
                j = l - 1


                while i <= j:
                    mid = i + (j - i) // 2

                    if indices[mid] == query:
                        i = mid
                        break
                    elif indices[mid] > query:
                        j = mid - 1
                    else:
                        i = mid + 1

                if i == 0:
                    val = min(indices[i + 1] - indices[i], (indices[i] - indices[l - 1]) % n)
                elif i == l - 1:
                    val = min(indices[i] - indices[i - 1], (indices[0] - indices[l - 1]) % n)
                else:
                    val = min(indices[i] - indices[i - 1], indices[i + 1] - indices[i])

                ans.append(val)


        return ans

nums = [2, 3, 4, 4, 3]
queries = [4]

print(Solution().solveQueries(nums, queries))