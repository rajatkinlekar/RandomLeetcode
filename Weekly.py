def toggleLightBulbs(bulbs: list[int]) -> list[int]:
    ans = []
    seen = {}

    for bulb in bulbs:
        seen[bulb] = seen.get(bulb, 0) + 1

    for bulb in seen.keys():
        val = seen[bulb]
        if val % 2 != 0:
            ans.append(bulb)

    ans.sort()

    return ans

def firstUniqueFreq(nums: list[int]) -> int:
    seen = {}

    for e in nums:
        seen[e] = seen.get(e, 0) + 1

    freq_map = {}

    for val in seen.values():
        freq_map[val] = freq_map.get(val, 0) + 1

    for e in nums:
        freq = seen[e]

        times = freq_map[freq]

        if times == 1:
            return e

    return -1

def almostPalindromic(s: str) -> int:

    n = len(s)
    max_len = 0

    for i in range(n):
        for j in range(n - 1, i, -1):
            idx1 = i
            idx2 = j

            c = 0

            cond = True


            while idx1 <= idx2:

                if c > 1:
                    cond = False
                    break

                if s[idx1] != s[idx2]:
                    c += 1

                idx1 += 1
                idx2 -= 1

            if cond:
                max_len = max(max_len, j - i + 1)

    return max_len


print(almostPalindromic("zzabba"))