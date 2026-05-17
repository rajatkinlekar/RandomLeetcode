import sys


class Solution:
    def main(self):
        # Reading first line: n and t
        try:
            line1 = sys.stdin.readline().split()
            if not line1:
                return
            n = int(line1[0])
            t = int(line1[1])

            # Reading second line: the list of times
            line2 = sys.stdin.readline().split()
            times = [int(x) for x in line2]

            # Printing the formatted output
            print(f"n = {n} and t = {t}")
            print()  # Empty line as per your example
            print(f"times = {times}")



            def check(mid: int) -> bool:

                c = 0

                for time in times:
                    c += mid // time

                return c >= t

            low = min(times) * t
            high = max(times) * t

            ans = -1

            while low <= high:
                mid = low + (high - low) // 2

                if check(mid):
                    ans = mid
                    high = mid - 1
                else:
                    low = mid + 1

            return ans

        except (ValueError, IndexError):
            print("Invalid input format.")

