class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
       
        # Sort the intervals by their starting points.
        intervals.sort()

        # Store the merged, non-overlapping intervals.
        merged = []

        # Process each interval in sorted order.
        for start, end in intervals:

            # If merged is empty or the current interval starts
            # after the last merged interval ends, there is no overlap.
            if len(merged) == 0 or start > merged[-1][1]:

                # Add the current interval as a separate interval.
                merged.append([start, end])

            else:

                # Get the ending point of the last merged interval.
                previousEnd = merged[-1][1]

                # Choose the larger ending point to cover both intervals.
                newEnd = max(previousEnd, end)

                # Update the ending point of the last merged interval.
                merged[-1][1] = newEnd

        # Return all non-overlapping intervals.
        return merged