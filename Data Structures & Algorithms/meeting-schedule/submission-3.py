"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:

        intervals.sort(key=lambda x: x.start)
        minheap = []
        
        for interval in intervals:
            if minheap and interval.start >= minheap[0]:
                heapq.heappop(minheap)
            heapq.heappush(minheap, interval.end)
        

        return len(minheap) <= 1