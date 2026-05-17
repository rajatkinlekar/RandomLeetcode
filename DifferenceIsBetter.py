def diffIsBetter(s: str) -> int:
    map = dict()

    for c in s:
        map[c] = map.get(c, 0) + 1

    ans = 0
    for val in map.values():
        ans += val - 1


    return ans


def numSteps(s: str) -> int:

    if s == "1":
        return 0

    c = 0

    while s != "1":

        n = len(s)

        if s[n - 1] == '0':
            s = s[:n - 1]
        else:
            i = n - 1
            t = ""

            while i >= 0 and s[i] == '1':
                t += "0"
                i -= 1

            if len(t) == n:
                s = "1" + t
            else:
                temp1 = s[:n - 1 - len(t)]
                temp2 = "1" + t

                s = temp1 + temp2


        c += 1

    return c


s = "10"
print(numSteps(s))