def minimumDeletions(s: str) -> int:
    c = 1
    char = s[0]

    n = len(s)
    arr = []

    for i in range(n):
        if i + 1 == n or s[i + 1] != char:
            arr.append(c)
            c = 1
            if i + 1 < n:
                char = s[i + 1]
        else:
            c += 1

    idx = 0
    m = len(arr)
    ans = 0

    for i in range(m - 1):
        idx += arr[i]

        if s[idx - 1] == 'b':
            ans += min(arr[i], arr[i + 1])

    return ans


s = "baababbaabbaaabaabbabbbabaaaaaabaabababaaababbb"

from typing import List


def longestBalanced(nums: List[int]) -> int:
    seen = set()
    n = len(nums)
    pref = dict()
    pref[0] = -1
    c1, c2 = 0, 0
    max_len = 0

    for i in range(n):

        e = nums[i]

        if e not in seen:
            if e % 2 == 0:
                c1 += 1
            else:
                c2 += 1

            seen.add(e)

        key = c1 - c2

        if key in pref:
            curr = i - pref[key]
            if curr > 1:
                max_len = max(max_len, curr)
        else:
            pref[key] = i

    return max_len





nums = [22, 36, 22]
print(longestBalanced(nums))
