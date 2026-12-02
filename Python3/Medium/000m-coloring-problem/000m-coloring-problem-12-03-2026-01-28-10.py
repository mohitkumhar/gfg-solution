class Solution:
    def graphColoring(self, adj, m):
        n = len(adj)
        color = [0] * n

        def isSafe(node, col):
            for neighbor in adj[node]:
                if color[neighbor] == col:
                    return False
            return True

        def solve(node):
            if node == n:
                return True

            for col in range(1, m + 1):
                if isSafe(node, col):
                    color[node] = col

                    if solve(node + 1):
                        return True

                    color[node] = 0

            return False

        return solve(0)
