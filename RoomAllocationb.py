from typing import List
from queue import PriorityQueue

class Solution:
    def roomAllocation(self, start, end):

        n = len(start)
        arrivalTimes = []

        for i in range(n):
            arrivalTimes.append([start[i], end[i]])

        arrivalTimes.sort(key=lambda x: x[0])

        pq = PriorityQueue()

        pq.put(arrivalTimes[0][1])

        rooms = 1

        for i in range(1, len(arrivalTimes)):

            s = arrivalTimes[i][0]
            e = arrivalTimes[i][1]

            if not pq.empty():
                if s < pq.queue[0]:
                    rooms += 1
                    pq.put(e)
                else:
                    pq.get()
                    pq.put(e)

        return rooms



start = [25, 0, 14, 24, 18, 3, 17]
end = [29, 25, 24, 26, 25, 23, 18]
print(Solution().roomAllocation(start, end))

