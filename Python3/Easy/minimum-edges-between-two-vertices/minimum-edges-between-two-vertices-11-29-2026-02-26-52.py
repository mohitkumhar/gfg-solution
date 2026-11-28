from collections import deque

class Solution:
    def minEdges(self, adj: list[list[int]], u: int, v: int) -> int:

        queue = deque([(u, 0)])
        visited = [False] * len(adj)
        visited[u] = True

        while queue:
            node, dist = queue.popleft()

            if node == v:
                return dist

            for nei in adj[node]:
                if not visited[nei]:
                    visited[nei] = True
                    queue.append((nei, dist + 1))

        return -1
