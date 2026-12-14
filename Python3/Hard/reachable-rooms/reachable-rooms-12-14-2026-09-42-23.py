class Solution:
    def reachableRooms(self, n: int, gates: list[list[int]]) -> int:

        adj = [[] for _ in range(n)]
        rev = [[] for _ in range(n)]

        for u, v in gates:
            u -= 1
            v -= 1
            adj[u].append(v)
            rev[v].append(u)

        visited = [False] * n
        order = []

        for i in range(n):
            if visited[i]:
                continue

            stack = [(i, 0)]
            visited[i] = True

            while stack:
                u, idx = stack[-1]

                if idx < len(adj[u]):
                    v = adj[u][idx]
                    stack[-1] = (u, idx + 1)

                    if not visited[v]:
                        visited[v] = True
                        stack.append((v, 0))
                else:
                    order.append(u)
                    stack.pop()

        comp = [-1] * n
        sizes = []

        for u in reversed(order):
            if comp[u] != -1:
                continue

            cid = len(sizes)
            size = 0
            stack = [u]
            comp[u] = cid

            while stack:
                node = stack.pop()
                size += 1

                for v in rev[node]:
                    if comp[v] == -1:
                        comp[v] = cid
                        stack.append(v)

            sizes.append(size)

        outdegree = [False] * len(sizes)

        for u, v in gates:
            u -= 1
            v -= 1

            if comp[u] != comp[v]:
                outdegree[comp[u]] = True

        sinks = [
            i for i in range(len(sizes))
            if not outdegree[i]
        ]

        return sizes[sinks[0]] if len(sinks) == 1 else 0
