"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        """
        Concept:
        1. What is the maximum overlap at any point.

        Steps:
        1. sort based on start of interval
        2. keep a counter of overlaps


        T: O(N)
        S: O(1)
        """
        overlaps, max_rooms = 0, 0
        
        start = sorted([i.start for i in intervals])
        end = sorted([i.end for i in intervals])
        s, e, n = 0, 0, len(start)

        while s < n:
            if start[s] < end[e]:
                s += 1
                overlaps += 1
                max_rooms = max(max_rooms, overlaps)
            else:
                e += 1
                overlaps -= 1
        max_rooms = max(max_rooms, overlaps)
        return max_rooms