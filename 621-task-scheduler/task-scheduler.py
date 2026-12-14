from collections import Counter, deque
import heapq
class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        ready = list(Counter(tasks).values())
        heapq.heapify_max(ready)

        cooldown = deque()
        time = 0
        while ready or cooldown:
            while cooldown and time >= cooldown[0][1]:
                cnt, _ = cooldown.popleft()
                heapq.heappush_max(ready, cnt)

            if ready:
                cnt = heapq.heappop_max(ready)
                cnt -= 1
                time += 1
                if cnt > 0:
                    cooldown.append((cnt, time + n))

            else:
                time = cooldown[0][1]

        return time

            




