class Solution:
    def isEulerCircuit(self, adj):
        n = len(adj)
        odd = 0
        start = -1

        for i in range(n):
            if len(adj[i]) % 2:
                odd += 1

            if len(adj[i]) > 0 and start == -1:
                start = i

        if odd > 2:
            return 0

        if start == -1:
            return 2

        visited = [False] * n
        stack = [start]
        visited[start] = True

        while stack:
            node = stack.pop()

            for nei in adj[node]:
                if not visited[nei]:
                    visited[nei] = True
                    stack.append(nei)

        for i in range(n):
            if len(adj[i]) > 0 and not visited[i]:
                return 0

        return 2 if odd == 0 else 1


