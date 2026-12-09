class Solution:
    def findMinCycle(self, adj: list[list[list[int]]]) -> int:

        n = len(adj)
        graph = [[] for _ in range(n)]
        edges = []

        edge_id = 0

        for u in range(n):
            for v, w in adj[u]:
                if u < v:
                    graph[u].append((v, w, edge_id))
                    graph[v].append((u, w, edge_id))
                    edges.append((u, v, w, edge_id))
                    edge_id += 1

        ans = float("inf")

        for u, v, w, skip in edges:
            dist = [float("inf")] * n
            dist[u] = 0

            pq = [(0, u)]

            while pq:
                d, node = heapq.heappop(pq)

                if d > dist[node]:
                    continue

                if node == v:
                    break

                for nei, wt, eid in graph[node]:
                    if eid == skip:
                        continue

                    new_dist = d + wt

                    if new_dist < dist[nei]:
                        dist[nei] = new_dist
                        heapq.heappush(pq, (new_dist, nei))

            ans = min(ans, w + dist[v])

        return ans
