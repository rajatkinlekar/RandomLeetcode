from typing import List

def sumOfSubArrays(nums: List[int]) -> int:
    c = 0
    n = len(nums)

    for i in range(n):
        c += nums[i] * (n - i) * (i + 1)

    return c

# 1 + 3 + 6 + 2 + 5 + 3 =
nums = [1, 2, 3, 4]

print(sumOfSubArrays(nums))