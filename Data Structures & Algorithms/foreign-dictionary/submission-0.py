
class Solution:
    def foreignDictionary(self, words: List[str]) -> str:

        # Store each character and the characters
        # that must come after it.
        adj = {}

        # Store the number of incoming dependencies
        # for each character.
        indegree = {}

        # Initialize every unique character, including
        # characters that have no ordering dependencies.
        for word in words:
            for char in word:
                if char not in adj:
                    adj[char] = set()
                    indegree[char] = 0

        # Compare every pair of adjacent words.
        for i in range(len(words) - 1):

            word1 = words[i]
            word2 = words[i + 1]

            # Compare only positions present in both words.
            minLen = min(len(word1), len(word2))

            # A longer word cannot appear before
            # its own shorter prefix.
            if len(word1) > len(word2) and \
               word1[:minLen] == word2[:minLen]:
                return ""

            # Find the first different character.
            for j in range(minLen):

                if word1[j] != word2[j]:

                    char1 = word1[j]
                    char2 = word2[j]

                    # char1 must appear before char2.
                    # Add the dependency only once.
                    if char2 not in adj[char1]:
                        adj[char1].add(char2)
                        indegree[char2] += 1

                    # Only the first difference determines
                    # the ordering of these two words.
                    break

        # Store characters with no remaining prerequisites.
        queue = deque()

        for char in indegree:
            if indegree[char] == 0:
                queue.append(char)

        # Store the characters in valid alien alphabet order.
        result = []

        while len(queue) > 0:

            # Process a character with no prerequisites.
            char = queue.popleft()
            result.append(char)

            # Remove its outgoing dependencies.
            for neighbor in adj[char]:

                indegree[neighbor] -= 1

                # This character is ready once all of
                # its prerequisites have been processed.
                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        # If some characters could not be processed,
        # the graph contains a cycle.
        if len(result) != len(indegree):
            return ""

        # Convert the ordered characters into a string.
        return "".join(result)