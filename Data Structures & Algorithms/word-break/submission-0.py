class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:

        n = len(s)

        # Store dictionary words for fast membership checking.
        words = set(wordDict)

        # No valid substring can exceed this length.
        maxLen = max(len(word) for word in wordDict)

        # Store whether each remaining suffix can be segmented.
        memo = {}

        def dfs(i):

            # Successfully segmented the entire string.
            if i == n:
                return True

            # Reuse an already calculated answer.
            if i in memo:
                return memo[i]

            # Try substrings starting at index i.
            # Limit their length to the longest dictionary word.
            for j in range(i + 1, min(n, i + maxLen) + 1):

                # Extract the candidate word.
                word = s[i:j]

                # Only explore valid dictionary words.
                if word in words:

                    # Check whether the remaining string is valid.
                    result = dfs(j)

                    # A successful path is sufficient.
                    if result == True:
                        memo[i] = True
                        return True

            # All possible choices failed.
            memo[i] = False
            return False

        # Start checking from the first character.
        return dfs(0)