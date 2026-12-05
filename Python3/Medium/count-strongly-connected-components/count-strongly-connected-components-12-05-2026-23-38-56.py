class Solution:
    def countSCC(self, adj):

        V = len(adj)

        visited = [False] * V
        stack = []

        def dfs(node):
            visited[node] = True

            for neighbour in adj[node]:
                if not visited[neighbour]:
                    dfs(neighbour)

            stack.append(node)

        for i in range(V):
            if not visited[i]:
                dfs(i)

        transpose = [[] for _ in range(V)]

        for i in range(V):
            for neighbour in adj[i]:
                transpose[neighbour].append(i)

        visited = [False] * V
        count = 0

        def dfs2(node):
            visited[node] = True

            for neighbour in transpose[node]:
                if not visited[neighbour]:
                    dfs2(neighbour)

        while stack:
            node = stack.pop()

            if not visited[node]:
                dfs2(node)
                count += 1

        return count
