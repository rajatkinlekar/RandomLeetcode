from typing import List


class Solution:
    def maximumBeauty(self, items: List[List[int]], queries: List[int]) -> List[int]:

        # sort the items arr based on the prices
        items.sort(key=lambda x: x[0])

        sorted_queries = sorted(queries)

        n = len(items)
        q = len(queries)

        i, j = 0, 0

        max_beauty = 0
        ans_map = {}

        while i < q and j < n:
            budget = sorted_queries[i]

            item_price = items[j][0]
            item_beauty = items[j][1]

            if item_price <= budget:
                max_beauty = max(max_beauty, item_beauty)
                j += 1
            else:
                ans_map[budget] = max_beauty
                i += 1

        while i < q:
            ans_map[sorted_queries[i]] = max_beauty
            i += 1

        ans = []

        for query in queries:
            val = ans_map[query]

            ans.append(val)

        return ans


items = [[193,732],[781,962],[864,954],[749,627],[136,746],[478,548],[640,908],[210,799],[567,715],[914,388],[487,853],[533,554],[247,919],[958,150],[193,523],[176,656],[395,469],[763,821],[542,946],[701,676]]
queries = [885,1445,1580,1309,205,1788,1214,1404,572,1170,989,265,153,151,1479,1180,875,276,1584]

print(Solution().maximumBeauty(items, queries))

#[962,962,962,962,746,962,962,962,946,962,962,919,746,746,962,962,962,919,962]