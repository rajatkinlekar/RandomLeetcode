from typing import List

class Solution:
    def survivedRobotsHealths(self, positions: List[int], healths: List[int], directions: str) -> List[int]:

        mapping = dict()
        positions_copy = []
        n = len(positions)

        for i in range(n):
            mapping[positions[i]] = [healths[i], directions[i]]
            positions_copy.append(positions[i])

        positions_copy.sort()
        ans = []

        for position in positions_copy:


            left_collision_dom = True

            while ans and mapping[position][1] == 'L' and mapping[ans[-1]][1] == 'R':

                 # current health is greater than prev
                if mapping[position][0] > mapping[ans[-1]][0]:
                    del mapping[ans.pop()]
                    mapping[position][0] -= 1

                # else if they're equal
                elif mapping[position][0] == mapping[ans[-1]][0]:
                    del mapping[ans.pop()]
                    del mapping[position]

                    left_collision_dom = False

                    break

                # prev health is one is dominant
                else:
                    mapping[ans[-1]][0] -= 1
                    left_collision_dom = False
                    del mapping[position]

                    break


            # add curr health only if left collision is dominant
            if left_collision_dom:
                ans.append(position)


        final_ans = []

        for position in positions:
            if position in mapping:

                final_ans.append(mapping[position][0])

        return final_ans



positions = [3,5,2,6]
healths = [10,10,15,12]
directions = "RLRL"

print(Solution().survivedRobotsHealths(positions, healths, directions))