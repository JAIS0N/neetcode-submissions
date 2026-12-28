class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        memo = {}

        def dfs(index, prev):

            if index == n:
                return 0

            # Reuse previously calculated result
            if (index, prev) in memo:
                return memo[(index, prev)]

            # Not pick
            notPick = dfs(index + 1, prev)

            # Pick
            pick = 0

            if prev == -1 or nums[index] > nums[prev]:
                pick = 1 + dfs(index + 1, index)

            # Store result
            memo[(index, prev)] = max(pick, notPick)

            return memo[(index, prev)]

        return dfs(0, -1)