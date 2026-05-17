class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:

        if s == t:
            return True

        mapping_1 = dict()
        mapping_2 = dict()

        n = len(s)

        for i in range(n):

            char_1 = s[i]
            char_2 = t[i]

            if char_2 not in mapping_1:
                mapping_1[char_2] = char_1
            else:
                mapped_char = mapping_1[char_2]

                if mapped_char != char_1:
                    return False

            if char_1 not in mapping_2:
                mapping_2[char_1] = char_2
            else:
                mapped_char = mapping_2[char_1]

                if mapped_char != char_2:
                    return False

        return True

s = "foo"
t = "bar"

print(Solution().isIsomorphic(s, t))