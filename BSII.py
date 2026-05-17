class Solution:
    def longestBalanced(self, s: str) -> int:

        n = len(s)

        def singleBalanced() -> int:

            c_single = 1
            max_len_single = 0

            for i in range(n):

                if i + 1 == n:
                    return max_len_single

                if s[i] != s[i + 1]:
                    max_len_single = max(max_len_single, c_single)
                    c_single = 1
                    continue


                c_single += 1

            return max_len_single

        def doubleBalanced(a: str, b: str) -> int:
            final_max = 0
            max_len = 0

            freq = {0: -1}

            c1, c2 = 0, 0

            for i in range(n):
                if s[i] == a:
                    c1 += 1
                elif s[i] == b:
                    c2 += 1
                else:
                    c1 = c2 = 0
                    final_max = max(final_max, max_len)
                    max_len = 0
                    freq = {0: -1}
                    continue

                d = c1 - c2

                if d in freq:
                    max_len = max(max_len, i - freq[d])
                else:
                    freq[d] = i

            return max(final_max, max_len)

        freq = {(0, 0): -1}

        c1, c2, c3 = 0, 0, 0
        max_len = 0

        for i in range(n):
            c = s[i]

            if c == 'a':
                c1 += 1
            elif c == 'b':
                c2 += 1
            else:
                c3 += 1

            d1 = c2 - c1
            d2 = c3 - c2

            key = (d1, d2)

            if key in freq:
                max_len = max(max_len, i - freq[key])
            else:
                freq[key] = i


        l1 = singleBalanced()
        l2 = doubleBalanced('a', 'b')
        l3 = doubleBalanced('a', 'c')
        l4 = doubleBalanced('b', 'c')


        return max(l1, l2, l3, l4, max_len)




ans = Solution().longestBalanced("abbac")

print(ans)
