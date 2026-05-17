class Solution:
    def numWaterBottles(self, numBottles: int, numExchange: int) -> int:

        extraBottlesAfterExchanging = numBottles // numExchange
        remainingEmptyBottles = numBottles % numExchange

        totalEmptyBottles = extraBottlesAfterExchanging + remainingEmptyBottles

        extra = extraBottlesAfterExchanging

        while totalEmptyBottles >= numExchange:

            extraBottlesAfterExchanging = totalEmptyBottles // numExchange
            remainingEmptyBottles = totalEmptyBottles % numExchange

            totalEmptyBottles = extraBottlesAfterExchanging + remainingEmptyBottles

            extra += extraBottlesAfterExchanging


        return numBottles + extra

n = 5
m = 5

print(Solution().numWaterBottles(n, m))