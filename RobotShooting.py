from typing import List

class Solution:
    def robotSim(self, commands: List[int], obstacles: List[List[int]]) -> int:

        # initial starting point
        max_path = 0
        x, y = 0, 0

        # initial direction
        direction = 'N'

        # moves count
        moves = 0

        # pre-computing the x and y obstacle set
        objs_set = set()

        for obstacle in obstacles:
            x_obs = obstacle[0]
            y_obs = obstacle[1]

            objs_set.add((x_obs, y_obs))


        def updateRight(direction: str) -> str:
            if direction == 'E':
                return 'S'
            elif direction == 'W':
                return 'N'
            elif direction == 'N':
                return 'E'
            else:
                return 'W'

        def updateLeft(direction: str) -> str:
            if direction == 'E':
                return 'N'
            elif direction == 'W':
                return 'S'
            elif direction == 'N':
                return 'W'
            else:
                return 'E'

        for command in commands:
            if command == -1:
                # update direction to right
                direction = updateRight(direction)
            elif command == -2:
                # update direction to left
                direction = updateLeft(direction)
            else:
                if direction == 'N':
                    for i in range(command):

                        if (x, y + 1) in objs_set:
                            break

                        y += 1

                    max_path = max(max_path, x * x + y * y)

                elif direction == 'E':
                    for i in range(command):

                        if (x + 1, y) in objs_set:
                            break

                        x += 1

                    max_path = max(max_path, x * x + y * y)

                elif direction == 'S':
                    for i in range(command):

                        if (x, y - 1) in objs_set:
                            break

                        y -= 1

                    max_path = max(max_path, x * x + y * y)

                else:
                    for i in range(command):

                        if (x - 1, y) in objs_set:
                            break

                        x -= 1

                    max_path = max(max_path, x * x + y * y)

        return max_path

commands = [4, -1, 3]
obstacles = []

print(Solution().robotSim(commands, obstacles))








