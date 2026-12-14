from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        result = []
        q = deque()

        for i,num in enumerate(nums):
            while q and num >= q[-1][1]:
                q.pop()

            q.append([i, num])

            if q[0][0] < i - k + 1:
                q.popleft()

            if i + 1 >= k:
                result.append(q[0][1])

        return result

