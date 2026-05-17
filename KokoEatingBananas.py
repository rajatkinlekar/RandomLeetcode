import math


def minEatingSpeed(piles, h):
    low = 1
    high = sum(piles)
    ans = -1

    while low <= high:
        mid = (low + high) // 2

        hours = getHours(piles, mid)

        if hours <= h:
            ans = mid
            high = mid - 1
        else:
            low = mid + 1

    return ans

def getHours(piles, k):
    hours = 0

    for pile in piles:
        if pile == k:
            hours += 1
        elif pile % k == 0:
            hours += pile // k
        else:
            hours += pile / k

    return hours

piles = [30,11,23,4,20]
h = 5

print(minEatingSpeed(piles, h))