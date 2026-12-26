class Solution:
    def numDecodings(self, s: str) -> int:

        n = len(s)

        # Store previously calculated decoding counts.
        memo = {}

        def dfs(i):

            # Successfully decoded the entire string.
            if i == n:
                return 1

            # Zero cannot start a valid decoding.
            if s[i] == "0":
                return 0

            # Reuse the previously calculated result.
            if i in memo:
                return memo[i]

            # Choice 1: Decode one digit.
            ways = dfs(i + 1)

            # Choice 2: Decode two digits if valid.
            if i + 1 < n:
                twoDigits = int(s[i:i + 2])

                if 10 <= twoDigits <= 26:
                    ways += dfs(i + 2)

            # Store the result to avoid repeated computation.
            memo[i] = ways

            return memo[i]

        # Start decoding from index 0.
        return dfs(0)