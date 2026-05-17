class Solution:
    def sortVowels(self, s: str) -> str:
        freq = {}
        vowels = set()

        vowels.add('a')
        vowels.add('e')
        vowels.add('i')
        vowels.add('o')
        vowels.add('u')

        for char in s:
            if char in vowels:
                freq[char] = freq.get(char, 0) + 1

        rev_map = dict()
        processed = set()

        for char in s:
            if char in vowels:
                freq_char = freq[char]
                pair = (freq_char, char)

                if pair not in processed:
                    if freq_char not in rev_map:
                        rev_map[freq_char] = [char]
                    else:
                        rev_map[freq_char].append(char)

                    processed.add(pair)


        keys = list(rev_map.keys())
        keys.sort(reverse=True)

        ans = ""
        i = 0
        j = 0
        k = 0

        for char in s:

            if char in vowels:
                key = keys[i]
                l = len(rev_map[key])

                if k > 0 and k % key == 0:
                    j += 1

                if j == l:
                    i += 1
                    k = 0
                    j = 0

                key = keys[i]
                char_list = rev_map[key]

                ans += char_list[j]
                k += 1

            else:
                ans += char

        return ans








s = "epjaoxemio"

print(Solution().sortVowels(s))