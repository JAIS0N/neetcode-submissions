class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
    

        # Sort intervals by their starting points.
        intervals.sort()

        # Count the number of intervals removed.
        removeCount = 0

        # Initially, no interval has been selected.
        previousEnd = float("-inf")

        # Process each interval in sorted order.
        for start, end in intervals:

            # If the intervals do not overlap, keep
            # the current interval and update previousEnd.
            if start >= previousEnd:
                previousEnd = end

            else:

                # The intervals overlap, so remove one.
                removeCount += 1

                # Keep the interval that ends earlier
                # to leave more room for future intervals.
                previousEnd = min(previousEnd, end)

        # Return the minimum number of intervals removed.
        return removeCount