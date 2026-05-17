class Solution:
    def checkStrings(self, s1: str, s2: str) -> bool:

        even_chars_map1 = dict()
        odd_chars_map1 = dict()
        even_chars_map2 = dict()
        odd_chars_map2 = dict()

        n = len(s1)

        for i in range(n):
            c1 = s1[i]
            c2 = s2[i]

            if i % 2 == 0:
                even_chars_map1[c1] = even_chars_map1.get(c1, 0) + 1
                even_chars_map2[c2] = even_chars_map2.get(c2, 0) + 1
            else:
                odd_chars_map1[c1] = odd_chars_map1.get(c1, 0) + 1
                odd_chars_map2[c2] = odd_chars_map2.get(c2, 0) + 1

        o1 = len(odd_chars_map1)
        o2 = len(odd_chars_map2)

        e1 = len(even_chars_map1)
        e2 = len(even_chars_map2)

        if o1 != o2 or e1 != e2:
            return False

        for key in odd_chars_map1.keys():
            if key not in odd_chars_map2:
                return False
            else:
                if odd_chars_map1[key] != odd_chars_map2[key]:
                    return False

        for key in even_chars_map1.keys():
            if key not in even_chars_map2:
                return False
            else:
                if even_chars_map1[key] != even_chars_map2[key]:
                    return False

        return True


s1 = "iovkcosxlypaqaaco"
s2 = "ioaxvyaclaqkocsop"

print(Solution().checkStrings(s1,s2))