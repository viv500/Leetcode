"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

import heapq
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key = lambda x: (x.start, x.end))

        endTimes = []
        for interval in intervals:
            if endTimes and endTimes[0] <= interval.start:
                heapq.heappop(endTimes)

            heapq.heappush(endTimes, interval.end)

        return len(endTimes)
        