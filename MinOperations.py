class Solution:
    def minCost(self, nums1: list[int], nums2: list[int]) -> int:

        map1 = dict()
        map2 = dict()
        map3 = dict()

        n = len(nums1)

        for i in range(n):
            e1 = nums1[i]
            e2 = nums2[i]

            map1[e1] = map1.get(e1, 0) + 1
            map2[e2] = map2.get(e2, 0) + 1

        for key in map1:
            val = abs(map1[key] - map2.get(key, 0))
            map3[key] = val

        min_cost = 0

        for key in map3:
            min_cost += map3[key] // 2

        return min_cost


nums1 = [1, 1, 2] # {1: 1, 2: 1}

nums2 = [1, 2, 2]

print(Solution().minCost(nums1, nums2))
