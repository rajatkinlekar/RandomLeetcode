def findKthPositive(arr, k: int) -> int:
    low = 0
    high = len(arr) - 1
    ans = -1
    cnt = 0

    while low <= high:
        mid = (low + high) // 2
        count = (arr[mid] - (mid + 1))
        cond = count < k

        if cond:
            cnt = count
            ans = mid
            low = mid + 1
        else:
            high = mid - 1

    if ans == -1:
        return k

    return arr[ans] + (k - cnt)


arr = [4, 5, 7]
k = 3


e2 = findKthPositive(arr, k)

print(e2)