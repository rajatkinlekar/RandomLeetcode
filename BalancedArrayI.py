from typing import List

class Solution:
    def longestBalanced(self, nums: List[int]) -> int:

        e_set = set()
        n = len(nums)
        max_len = 0

        for i in range(n):
            o, e = 0, 0
            e_set.clear()

            for j in range(i, n):

                el = nums[j]

                if el not in e_set:
                    if el % 2 == 0:
                        e += 1
                    else:
                        o += 1

                    e_set.add(el)


                if o > 0 and o == e:
                    max_len = max(max_len, j - i + 1)

        return max_len

nums = [1, 2, 3, 4]

print(Solution().longestBalanced(nums))