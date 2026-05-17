from typing import List

def fun(nums: List[int], i = 0) -> int:
    if i == len(nums) - 1:
        return nums[i]


    val_from_below_calls = fun(nums, i + 1)

    return nums[i] + val_from_below_calls

def exp(x: int, n=3) -> int:
    if n == 0:
        return 1

    if n == 1:
        return x

    val = exp(x, n // 2)

    if n % 2 == 0:
        return val ** 2
    else:
        return x * (val ** 2)

def isPowerOfThree(n: int) -> bool:
    if n == 0:
        return False

    if n == 1 or n == -1:
        return True


    val = (n // 3) % 3 == 0 or n == 3

    return val and isPowerOfThree(n // 3)


print(isPowerOfThree(27))