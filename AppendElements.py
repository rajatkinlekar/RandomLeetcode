def appendElements(nums, k):

    i = 1
    currSum = 0
    c = 0
    my_set = set()

    for e in nums:
        my_set.add(e)

    while True:
        if c == k:
            break

        if i not in my_set:
            currSum += i
            c += 1

        i += 1

    return currSum

nums = [1, 6, 8]
k = 2

print(appendElements(nums, k))
