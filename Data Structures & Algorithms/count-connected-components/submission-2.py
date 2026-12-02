class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        # Initially every node is its own parent
        parent = [i for i in range(n)]

        # Initially every component contains one node
        size = [1] * n

        # Initially there are n separate components
        count = n

        def find(x):
            # Find the root parent of x
            if parent[x] != x:
                parent[x] = find(parent[x])

            return parent[x]

        def union(a, b):
            rootA = find(a)
            rootB = find(b)

            # Already in the same component
            if rootA == rootB:
                return False

            # Attach smaller component to larger component
            if size[rootA] < size[rootB]:
                rootA, rootB = rootB, rootA

            parent[rootB] = rootA
            size[rootA] += size[rootB]

            return True

        for a, b in edges:
            if union(a, b):
                count -= 1

        return count