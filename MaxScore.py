from typing import List

class Solution:
    def bestTeamScore(self, scores: List[int], ages: List[int]) -> int:

        n = len(scores)
        age_score_map = dict()

        for i in range(n):
            age_score_map[ages[i]] = age_score_map[ages[i]].append(scores[i]) if ages[i] in age_score_map else [scores[i]]

        max_score = 0

        min_threshold = max_threshold = 0

        for age in age_score_map:
            min_threshold = age_score_map[age][0]
            max_threshold = age_score_map[age][0]
            for score in age_score_map[age]:
                max_score

        return max_score


scores = [4, 5, 6, 5]
ages = [2, 1, 2, 1]

print(Solution().bestTeamScore(scores, ages))