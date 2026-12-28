"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        from typing import List

        # Sort meetings by their starting times.
        intervals.sort(key=lambda interval: interval.start)

        # Store the ending time of each allocated meeting room.
        minHeap = []

        # Process each meeting in chronological order.
        for interval in intervals:

            # Get the current meeting's start and end times.
            start = interval.start
            end = interval.end

            # If the earliest-ending room is available,
            # remove its old ending time to reuse that room.
            if len(minHeap) > 0 and minHeap[0] <= start:
                heapq.heappop(minHeap)

            # Assign the current meeting to a room.
            # Either reuse an existing room or create a new one.
            heapq.heappush(minHeap, end)

        # Each heap element represents one allocated room.
        return len(minHeap)