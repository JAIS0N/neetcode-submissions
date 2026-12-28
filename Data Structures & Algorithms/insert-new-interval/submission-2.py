class Solution:
    def insert(self, intervals: List[List[int]],
               newInterval: List[int]) -> List[List[int]]:

        result = []

        for i in range(len(intervals)):

            current = intervals[i]

            # Case 1: Before
            if current[1] < newInterval[0]:
                result.append(current)

            # Case 2: After
            elif current[0] > newInterval[1]:
                result.append(newInterval)
                return result + intervals[i:]

            # Case 3: Overlap
            else:
                newInterval = [
                    min(current[0], newInterval[0]),
                    max(current[1], newInterval[1])
                ]

        result.append(newInterval)

        return result