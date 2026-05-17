class Solution:
    def makeLargestSpecial(self, s: str) -> str:
        c0, c1 = 0, 0

        n = len(s)
        indices = []
        map = {}
        pref = {0 : -1}

        for i in range(n):

            if s[i] == '0':
                c0 += 1
            else:
                c1 += 1

            key = c1 - c0

            if s[i] == '0':
                if key in pref:
                    prev_idx = pref[key]
                    freq = i - pref[key]

                    if prev_idx == -1 or s[prev_idx - 1] == '0':
                        start = prev_idx + 1
                        end = i

                        key = (start, end)

                        if key in map:
                            arr = map.pop(key)  # removes and returns value
                            arr.append(freq)
                            map[(key[0], i)] = arr
                        else:
                            map[key] = [freq]
                    else:
                        key = (i - 1, -1)
                        map[key] = [freq // 2]

            pref[c1 - c0] = i

        print()
print(Solution().makeLargestSpecial("11011000"))

