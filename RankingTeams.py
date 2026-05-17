from typing import List

class Solution:
    def rankTeams(self, votes: List[str]) -> str:
        index_map = dict()
        n = len(votes)
        m = len(votes[0])


        for i in range(m):
            counts = dict()
            freq_map = dict()

            for j in range(n):
                counts[votes[j][i]] = counts.get(votes[j][i], 0) + 1

            for key in counts:
                val = counts[key]

                if val not in freq_map:
                    freq_map[val] = [key]
                else:
                    freq_map[val].append(key)

            index_map[i] = freq_map

        already_solved = set()

        def tie_breaker(tied_els: set, ans: str, j: int, m: int) -> str:

            freq_map = index_map[j]

            freqs_desc = sorted(freq_map.keys(), reverse=True)
            tied = set()

            for freq in freqs_desc:
                values = freq_map[freq]

                k = 0
                for el in values:
                    if el not in already_solved and (len(tied_els) == 0 or el in tied_els):
                        k += 1

                if k <= 1:

                    for val in values:
                        if val not in already_solved and val in tied_els:
                            already_solved.add(val)
                            ans += val
                else:

                    for val in values:
                        if val not in already_solved and (len(tied_els) == 0 or val in tied_els):
                            tied.add(val)

                    st = tie_breaker(tied, "", i + 1, m)

                    ans += st

            for val in sorted(tied):
                if val not in already_solved:
                    already_solved.add(val)
                    ans += val

            return ans

        ans = ""
        for i in range(m):
            ans += tie_breaker(set(), "", i, m)

        return ans


#VWFHSJARNPEMOXLTUKICZGYQ
#VWFRNUTKCEMPHSJLIOXQZGAY
votes = ["AA", "AA", "BD", "BD", "CK", "CK", "FK"]
print(Solution().rankTeams(votes))