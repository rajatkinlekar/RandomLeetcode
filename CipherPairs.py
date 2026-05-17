class Solution:
    def countPairs(self, words: list[str]) -> int:
        m = len(words[0])
        n = len(words)

        if m == 1:
            return (n * (n - 1)) // 2

        diffMap = dict()

        for word in words:

            curr_arr = [0] * (m - 1)

            for i in range(m - 1):

                a = ord(word[i])
                b = ord(word[i + 1])
                c = 0

                if a <= b:
                    c = b - a
                else:
                    c = (26 + b) - a

                curr_arr[i] = c

            key = tuple(curr_arr)
            diffMap[key] = 1 if key not in diffMap else diffMap[key] + 1

        return sum((v * (v - 1)) // 2 for v in diffMap.values())





words = ["aa", "aa", "aa"]
print(Solution().countPairs(words))