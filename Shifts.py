from typing import List

class Solution:
    def reverseByType(self, s: str) -> str:

        def rev(s: List[str], isLetter: bool) -> List[str]:
            n = len(s)
            i = 0
            j = n - 1

            cond = False

            while i < j:

                ord1 = ord(s[i]) - ord('a')
                ord2 = ord(s[j]) - ord('a')

                if isLetter:
                    while i < n and not 0 <= ord1 <= 25:
                        i += 1
                        if i >= n:
                            break
                        ord1 = ord(s[i]) - ord('a')

                    while j >= 0 and not 0 <= ord2 <= 25:
                        j -= 1
                        if j < 0:
                            break
                        ord2 = ord(s[j]) - ord('a')
                else:
                    while i < n and 0 <= ord1 <= 25:
                        i += 1
                        if i >= n:
                            break
                        ord1 = ord(s[i]) - ord('a')

                    while j >= 0 and 0 <= ord2 <= 25:
                        j -= 1
                        if j < 0:
                            break
                        ord2 = ord(s[j]) - ord('a')

                if i >= j or j >= n:
                    break

                temp = s[i]
                s[i] = s[j]
                s[j] = temp

                i += 1
                j -= 1

            return s


        l1 = rev(list(s), True)
        l2 = rev(l1, False)

        return "".join(l2)

s = "!@#$%^&*()"
print(Solution().reverseByType(s))
