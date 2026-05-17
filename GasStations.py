class Solution:
    def minMaxDist(self, stations, k):

        n = len(stations)

        low = 0
        high = stations[n - 1] - stations[0]

        sol = Solution()

        ans = -1

        while low <= high:

            mid = (low + high) / 2

            stationsRequired = sol.getNumberOfStationsRequired(stations, mid, n)

            decimalPlaces = sol.get_decimal_places(mid)

            if stationsRequired <= k:
                ans = mid
                high = mid - (1 * pow(10, -1 * decimalPlaces))
            else:
                low = mid + (1 * pow(10, -1 * decimalPlaces))

        return round(float(ans), 2)

    def getNumberOfStationsRequired(self, stations, capacity, n):

        i = 1
        stationsCnt = 0

        while i < n:

            adjacentDistance = stations[i] - stations[i - 1]

            if adjacentDistance > capacity:
                j = 2

                while adjacentDistance / j > capacity:
                    j += 1

                stationsCnt += j - 1

            i += 1

        return stationsCnt




    def get_decimal_places(self, num):

        # Convert to string and remove any trailing zeros
        num_str = str(float(num)).rstrip('0').rstrip('.')

        # Check if there's a decimal point
        if '.' in num_str:
            # Return the count of digits after the decimal point
            decimal_part = num_str.split('.')[1]
            return int(len(decimal_part))
        else:
            # No decimal places
            return int(0)

stations = [2, 3, 11, 12, 13]
k = 2

print(Solution().minMaxDist(stations, k))
