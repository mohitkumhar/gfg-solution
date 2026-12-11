from collections import deque


class Solution:
    def diameter(self, adj: list) -> int:
        n = len(adj)

        def bfs(start):
            q = deque([(start, 0)])
            visited = [False] * n
            visited[start] = True

            farthest = start
            max_dist = 0

            while q:
                node, dist = q.popleft()

                if dist > max_dist:
                    max_dist = dist
                    farthest = node

                for nei in adj[node]:
                    if not visited[nei]:
                        visited[nei] = True
                        q.append((nei, dist + 1))

            return farthest, max_dist

        farthest, _ = bfs(0)
        _, diameter = bfs(farthest)

        return diameter
